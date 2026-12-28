#!/usr/bin/env python3
"""Check that the arithmetic shown to learners agrees with itself and with the stored answer keys.

Two checks run over the committed course packages:

1. equation: when both sides of an ``=`` or ``≈`` are plain numbers (functions, powers, units and simple LaTeX
   are understood), both sides are evaluated and compared. The allowance comes from the digits on display, so
   ``2.0 / 3.0 = 0.67`` passes and ``2.0 / 3.0 = 0.76`` does not.
2. key: the worked solution of a numeric item must arrive at the stored answer key within its tolerance.

An equation containing a symbol the tool does not recognise is skipped, never guessed at. The tool cannot tell
whether the right formula was chosen, whether a source supports a claim, or whether a course is any good. A clean
run is evidence of consistent arithmetic only; it is not a subject-matter review.

    python tools/worked_arithmetic_audit.py            # print findings
    python tools/worked_arithmetic_audit.py --check    # exit 1 on a finding that is not a recorded exception
    python tools/worked_arithmetic_audit.py --json     # machine-readable findings
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COURSES = ROOT / "content" / "courses"
EXCEPTIONS = ROOT / "tools" / "worked_arithmetic_exceptions.json"

SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")
FUNCTIONS = {
    "sqrt": math.sqrt, "exp": math.exp, "ln": math.log, "log10": math.log10, "log2": math.log2, "log": math.log10,
    "sin": math.sin, "cos": math.cos, "tan": math.tan, "arcsin": math.asin, "arccos": math.acos, "arctan": math.atan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan, "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
    "arcsinh": math.asinh, "asinh": math.asinh, "arccosh": math.acosh, "acosh": math.acosh, "arctanh": math.atanh,
    "atanh": math.atanh, "erf": math.erf, "erfc": math.erfc, "abs": abs,
}
INVERSE_TRIG = {math.asin, math.acos, math.atan}
FORWARD_TRIG = {"sin", "cos", "tan"}
INVERSES = {"sin": math.asin, "cos": math.acos, "tan": math.atan, "sinh": math.asinh, "cosh": math.acosh,
            "tanh": math.atanh}
NUMBER_WORDS = {word: value for value, word in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen twenty".split())}

_PREFIXED = {
    "m": "k c m µ μ u n p f", "g": "k m µ μ u n p f", "s": "m µ μ u n p f", "L": "m µ μ u n p f d", "l": "m µ μ",
    "M": "m µ μ u n p f", "mol": "k m µ μ u n p f", "V": "k M m µ μ u n", "A": "k m µ μ u n p f", "W": "k M G m µ μ u n",
    "J": "k M G m µ μ u n p f", "N": "k M m µ μ u n p f", "Pa": "k M G m µ μ u h", "Hz": "k M G T m", "Ω": "k M G m",
    "Ohm": "k M G m", "ohm": "k M G m", "F": "m µ μ u n p f", "H": "m µ μ u n p", "S": "m µ μ u n p", "C": "m µ μ u n p f",
    "T": "m µ μ u n", "eV": "k M G m", "Gy": "m k c µ μ", "Sv": "m µ μ", "Bq": "k M G T", "Ci": "m µ μ n", "bar": "m",
    "cal": "k", "Wh": "k M G", "B": "k K M G T", "bit": "k M G", "FLOP": "G T M", "mm": "", "K": "m", "Da": "k M",
    "rad": "m µ μ n",
}
UNITS = set(_PREFIXED) | {prefix + base for base, prefixes in _PREFIXED.items() for prefix in prefixes.split()}
UNITS |= set(
    "min h hr hours hour d day days week weeks yr year years rad deg degrees sr rpm atm Torr mmHg psi Å U IU CU ppm ppb dB dBm "
    "dBi Np bits byte bytes cells cell fold ratio kcal Btu lb t kt ha au a.u. sec seconds second minutes minute "
    "cycles cycle photons photon electrons electron counts count cpm dpm GWd MWd MWh kWh GWh MWe MWt kWe kWt VA kVA "
    "MVA var kvar cP mPa pN nN CFU PFU MOI vg copies copy reads read gal cd lm lx Pas mils mil mol% wt% vol% pp "
    "pcm percent million billion CPM arcsec bm molecules".split())

TOKEN = re.compile(
    r"(?P<num>\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|\.\d+)|(?P<pow>\*\*)|(?P<op>[*/+\-()])|(?P<eq>[=≈])|(?P<const>π)"
    r"|(?P<word>(?:(?!π)[^\W\d])(?:(?!π)[\w'′])*)|(?P<pct>[%‰°])|(?P<space>\s+)|(?P<other>.)", re.S)
# Punctuation that can stand next to a complete expression. Everything else (|, ±, ∫, …) makes it unreadable.
BOUNDARY = set(",;.:!?\"“”‘’—→⇒<>≤≥≪≫~\n[]{}…✓✗&")
NATURAL_WORD = re.compile(r"[a-z]{2,}|[A-Z][a-z]{2,}|[A-Z]{3,}")
# Words after which a sign or an opening parenthesis starts a new expression rather than continuing "f(3)" or "x - 1".
CONNECTORS = set("a an and are as at be equals for from gives giving hence is leaves leaving namely of or so than that the then "
                 "thus to totaling totalling was with yield yielding yields".split())
# Conversion factors, offered only when a unit of that family is written on one of the two sides. Powers of ten are
# always allowed between different units, because prefixes and percentages change nothing else.
CONVERSIONS = tuple((re.compile(rf"(?<![A-Za-z])(?:{units})(?![A-Za-z])"), factors) for units, factors in (
    ("min|minutes?|h|hrs?|hours?|d|days?|weeks?|yr|years?|rpm|cpm|dpm|L/min",
     (60, 3600, 24, 86400, 1440, 7, 168, 365, 365.25, 8760, 8766, 31536000, 31557600, 525600)),
    ("rad|[mµμn]rad|deg|degrees|rpm|cycles?|Hz|[kMGT]Hz|arcsec", (180 / math.pi, 2 * math.pi, 30 / math.pi, 648000 / math.pi)),
    ("mmHg|Torr|atm|psi", (133.322, 760, 101.325, 6.89476, 14.6959, 51.7149)),
    ("k?cal", (4.184, 4.1868)), ("Btu", (1055.06, 3.412)), ("[kMG]?eV", (1.602177, 96.4853, 8.06554)), ("u|k?Da", (1.66054,)),
    ("mils?|in|ft", (2.54, 0.3048)), ("bits?|[kKMG]?B|bytes?", (8, 1024, 1024**2)), ("Ci|[mµμn]Ci", (3.7,)),
    ("[mµμnpf]?M|mol|molecules|cells?|copies|photons?|[kM]?J/mol", (6.02214, 96.4853)), (r"cm\^-1", (83.5935,)), ("[kM]?Wh", (3.6, 3600)), ("lb", (4.53592,)),
))
DEGREE = re.compile("°(?![CF])")
PRECISION_WORDING = re.compile(
    r"significant fig|decimal place|decimals|\bdigits\b|nearest|whole number|\binteger\b"
    r"|\bexact(?:ly)? (?:count|integer|fraction|value)|round(?:ed)? to|places after",
    re.I,
)

class Unreadable(Exception):
    """The tokens do not form a purely numeric expression."""


@dataclass
class Token:
    kind: str
    value: str
    start: int
    spaced: bool


@dataclass
class Node:
    """A small expression tree. ``half`` is half of the last displayed digit of a literal."""

    kind: str
    value: object = None
    children: list = field(default_factory=list)
    half: float = 0.0

    def literals(self):
        if self.kind == "num":
            yield self
        for child in self.children:
            yield from child.literals()

    def evaluate(self, log=math.log10, degrees=False):
        kids = [child.evaluate(log, degrees) for child in self.children]
        if self.kind == "num":
            return self.value
        if self.kind == "neg":
            return -kids[0]
        if self.kind == "call":
            if degrees and self.half and self.value in (math.sin, math.cos, math.tan):
                kids = [math.radians(kids[0])]
            return (log if self.value is math.log10 and self.half else self.value)(*kids)
        left, right = kids
        if self.kind == "+":
            return left + right
        if self.kind == "-":
            return left - right
        if self.kind == "*":
            return left * right
        if self.kind == "/":
            return left / right
        if abs(right) > 400:
            raise OverflowError
        result = left ** right
        if isinstance(result, complex):
            raise ValueError
        return result


# The base of a bare "log" and the unit of a bare trigonometric argument are not stated, so each reading is tried.
READINGS = ((math.log10, False), (math.log, False), (math.log10, True))


def value_and_allowance(node: Node, log=math.log10, degrees=False):
    """Return the value and how far display rounding of its literals could move it."""
    try:
        base = node.evaluate(log, degrees)
        allowance = 0.0
        for literal in node.literals():
            if not literal.half:
                continue
            original, moved = literal.value, []
            for candidate in (original + literal.half, original - literal.half):
                literal.value = candidate
                try:
                    moved.append(abs(node.evaluate(log, degrees) - base))
                except (ArithmeticError, ValueError):
                    pass
            literal.value = original
            allowance += max(moved, default=0.0)
        return (float(base), allowance) if math.isfinite(base) else None
    except (ArithmeticError, ValueError, TypeError):
        return None


def _braced(text: str, start: int):
    """Return the contents of the balanced {...} group at ``start`` and the index after it."""
    depth = 0
    for index in range(start, len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:index], index + 1
    raise ValueError("unbalanced braces")


def _argument(text: str, start: int):
    while start < len(text) and text[start] == " ":
        start += 1
    if start < len(text) and text[start] == "{":
        return _braced(text, start)
    if start < len(text) and text[start] != "\\":
        return text[start], start + 1
    raise ValueError("unsupported argument")


def _expand(text: str, command: str, arity: int, render) -> str:
    pattern = re.compile(re.escape(command) + r"(?![A-Za-z])")
    while (match := pattern.search(text)):
        try:
            position, arguments = match.end(), []
            for _ in range(arity):
                argument, position = _argument(text, position)
                arguments.append(argument)
            text = text[:match.start()] + render(*arguments) + text[position:]
        except ValueError:
            text = text[:match.start()] + " unreadable_cmd " + text[match.end():]
    return text


def _mark_variables(text: str) -> str:
    """Prime every bare letter: in math mode "25 K" is 25 times K, while "25 \\text{ K}" is a temperature."""
    upright = re.compile(r"\\(?:mathrm|text|operatorname|textrm|mbox|rm|mathsf)\s*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|\\[A-Za-z]+")
    pieces, last = [], 0
    for match in upright.finditer(text):
        pieces += [re.sub(r"(?<![A-Za-z])(?!e\s*\^)([A-Za-z])(?![A-Za-z])", r"\1′", text[last:match.start()]), match.group()]
        last = match.end()
    return "".join(pieces) + re.sub(r"(?<![A-Za-z])(?!e\s*\^)([A-Za-z])(?![A-Za-z])", r"\1′", text[last:])


def latex_to_plain(text: str) -> str:
    """Rewrite the LaTeX subset used in the lessons as the plain notation used in question banks."""
    text = re.sub(r"\\(?:d|t|c)frac(?![A-Za-z])", r"\\frac", text)
    text = re.sub(r"\\frac\s*(\d)\s*(\d)", r"\\frac{\1}{\2}", text)
    text = re.sub(r"(?<=\d)\{,\}(?=\d)", "", text)
    text = re.sub(r"\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big|bigg|Bigg|displaystyle|textstyle|limits|nolimits)(?![A-Za-z])\.?",
                  "", text)
    text = re.sub(r"\\mu\s*\\(?:mathrm|text|rm)\s*\{\s*", r"\\mathrm{μ", text)
    text = _mark_variables(text)
    text = re.sub(r"\\sqrt\s*\[(\d+)\]", r"\\nthroot{\1}", text)
    for command in ("\\mathrm", "\\text", "\\operatorname", "\\mathbf", "\\textbf", "\\boldsymbol", "\\mathit", "\\textit",
                    "\\boxed", "\\rm", "\\mathsf", "\\textrm", "\\mbox"):
        text = _expand(text, command, 1, lambda body: " " + body + " " if not body.startswith("μ") else " " + body + " ")
    text = _expand(text, "\\nthroot", 2, lambda degree, body: f" (({body})**(1/{degree}))")
    text = _expand(text, "\\sqrt", 1, lambda body: f" sqrt({body})")
    text = _expand(text, "\\frac", 2, lambda top, bottom: f" (({top})/({bottom}))")
    # A thin space before a bracketed number is a product, as in "0.023\\,(30000)^{0.8}"; before a bracketed quantity
    # with a unit or a percent sign, as in "0.500\\,(50.0\\%)", it introduces a restatement.
    text = re.sub(r"(?<=[\d)}])\s*\\[,;:!]\s*(?=\(\s*[-+]?[\d.(])(?!\(\s*[-+]?[\d.,{}]+\s*(?:\\?%|\\?[A-Za-zµμΩ°])[^()^+*]*\))",
                  "*", text)
    text = re.sub(r"\^\s*(?:\{\s*\\circ\s*\}|\\circ)", "°", text)
    text = re.sub(r"\\log\s*_\s*(?:\{\s*(10|2)\s*\}|(2))", lambda m: " log" + (m.group(1) or m.group(2)) + " ", text)
    text = re.sub(r"\\\\\s*(?:\[[^\]]*\])?\s*&?\s*(?==|\\approx)", " ", text)
    for source, target in (("\\\\", " ; "), ("&", " "), ("\\times", "*"), ("\\cdot", "*"), ("\\div", "/"), ("\\approx", "≈"),
                           ("\\simeq", "≈"), ("\\cong", "≈"), ("\\%", "%"), ("\\pi", "π"), ("\\mu", "μ"), ("\\Omega", "Ω"),
                           ("\\pm", "±"), ("\\$", " unreadable_cmd "), ("\\,", " "), ("\\;", " "), ("\\:", " "), ("\\!", ""),
                           ("\\ ", " "), ("~", " ")):
        text = re.sub(re.escape(source) + (r"(?![A-Za-z])" if source[-1].isalpha() else ""), target, text)
    text = re.sub(r"\\(?:q?quad|implies|Rightarrow|rightarrow|to|Longrightarrow|le|leq|ge|geq|ll|gg|lt|gt|ne|neq|sim|propto)"
                  r"(?![A-Za-z])", " ; ", text)
    text = re.sub(r"\\(exp|ln|log|sin|cos|tan|arcsin|arccos|arctan|sinh|cosh|tanh)(?![A-Za-z])", r" \1", text)
    text = re.sub(r"_\s*\{([^{}]*)\}", lambda m: "_" + re.sub(r"\W+", "", m.group(1)) + "_", text)
    while re.search(r"\^\s*\{[^{}]*\}", text):
        text = re.sub(r"\^\s*\{([^{}]*)\}", r"**(\1)", text)
    text = re.sub(r"\\[A-Za-z]+", " unreadable_cmd ", text)
    return text.translate(str.maketrans("{}[]", "()()"))


def markdown_to_plain(text: str) -> str:
    text = re.sub(r"```.*?```", "\n", text, flags=re.S)
    pieces = re.split(r"(\$\$.+?\$\$|\$[^$\n]+?\$)", text, flags=re.S)
    plain = []
    for piece in pieces:
        if piece.startswith("$$"):
            plain.append(" ; " + latex_to_plain(piece[2:-2]) + " ; ")
        elif piece.startswith("$") and len(piece) > 1:
            plain.append(" " + latex_to_plain(piece[1:-1]) + " ")
        else:
            piece = re.sub(r"\]\([^)\s]*\)", "] ", piece).replace("**", "").replace("`", " ")
            plain.append(re.sub(r"(?m)(?<!\|)\|(?!\|)", " ; ", piece))
    return "".join(plain)


def normalise(text: str) -> str:
    text = re.sub(r"[\u2009\u202f\xa0\u200a]", " ", text)
    text = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", text)
    text = re.sub(r"(?<=\d)×(?=[\s,.;:!?)]|$)(?!\s*[\d(])", " fold", text)
    text = re.sub(r"(?<=\d)\s*(?:×|\*)(?=\s*\(\s*[+~])", " fold ", text)
    text = re.sub(r"(?<=\d)\s*(?:×|\*)(?=\s*\(\s*[-+−]?[\d.]+\s*dB)", " fold ", text)
    text = re.sub(r"(?<=\d)\s+x\s+(?=\d)", " * ", text)
    text = text.replace("per cent", "percent").translate(str.maketrans("[]", "()"))
    text = re.sub(r"(_\w+,\w+)=[-−]?\d+(?=\s*=)", r"\1", text)  # the stress ratio in "N_f,R=-1 = …" is a label
    text = re.sub(r"(_\w+),(?=\w)", r"\1_", text)
    text = re.sub(r"(?<=[A-Za-z])/\d+ (?=d\b|days\b)", "/", text)  # "kg/180 d" is a rate, not a division by 180
    text = re.sub(r"\^1/2\b", "^(1/2)", text)
    text = re.sub(r"(?<=\d )(s|min|h|d|K|m|M|cm|mm|mol|L|kg)[-−](\d)\b(?!\s*[\d.(*/×])", r"\1**(-\2)", text)
    for source, target in (("×", "*"), ("·", "*"), ("⋅", "*"), ("−", "-"), ("÷", "/"), ("√", " sqrt"), ("≃", "≈"), ("½", "(1/2)")):
        text = text.replace(source, target)
    text = re.sub(r"([⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "**(" + m.group(1).translate(SUPERSCRIPTS) + ")", text)
    text = re.sub(r"\blog_?(10|2)(?=\s*\()|\blog_?(10|2)\b", lambda m: "log" + (m.group(1) or m.group(2)), text)
    text = re.sub(r"\blog₁₀", "log10", text)
    text = re.sub(r"\blog₂", "log2", text)
    text = re.sub(r"(?<=\d)-(?=[A-Za-z]{2,})", " ", text)
    return re.sub(r"\^", "**", text)


def tokenise(text: str) -> list[Token]:
    tokens, spaced = [], True
    for match in TOKEN.finditer(text):
        kind = match.lastgroup
        if kind == "space":
            if "\n\n" in match.group():
                tokens.append(Token("other", "\n", match.start(), True))
            spaced = True
            continue
        tokens.append(Token(kind, match.group(), match.start(), spaced))
        spaced = False
    return tokens


class Parser:
    """Recursive-descent parser. ``strict`` reads "100/2π" and "4/500 × 10^6" from left to right, as a calculator does;
    otherwise "2π" and "500 × 10^6" bind first, as most authors intend."""

    def __init__(self, tokens: list[Token], position: int, strict: bool = False):
        self.tokens, self.position, self.strict = tokens, position, strict

    def peek(self, offset: int = 0) -> Token:
        index = self.position + offset
        return self.tokens[index] if index < len(self.tokens) else Token("end", "", -1, True)

    def expression(self):
        node, unit = self.term()
        while self.peek().value in ("+", "-") and self.peek().kind == "op":
            mark = self.position
            operator = self.peek().value
            self.position += 1
            try:
                right, right_unit = self.term()
            except Unreadable:
                self.position = mark
                break
            if {unit, right_unit} == {"°", "rad"}:
                scale = Node("num", 180 / math.pi)
                node = Node("*", children=[node, scale]) if unit == "rad" else node
                right = Node("*", children=[right, scale]) if right_unit == "rad" else right
                unit = right_unit = "°"
            if unit != right_unit and (unit and right_unit or "/" in unit + right_unit):
                raise Unreadable("a sum mixes units")
            node, unit = Node(operator, children=[node, right]), unit or right_unit
        return node, unit

    def term(self):
        node, unit = self.factor()
        while True:
            token, mark = self.peek(), self.position
            if token.kind == "op" and token.value in "*/":
                self.position += 1
                try:
                    right, right_unit = self.factor()
                except Unreadable:
                    self.position = mark
                    break
                node = Node(token.value, children=[node, right])
                unit = f"{unit}{token.value}{right_unit}" if right_unit else unit
            elif not unit and ((token.value == "(" and not token.spaced) or token.kind == "const"
                               or (token.kind == "word" and (token.value in FUNCTIONS or token.value == "pi"))):
                try:
                    right, right_unit = self.power()
                except Unreadable:
                    self.position = mark
                    break
                node, unit = Node("*", children=[node, right]), right_unit
            else:
                break
        return node, unit

    def factor(self):
        if self.peek().kind == "op" and self.peek().value in "+-":
            sign = self.peek().value
            self.position += 1
            node, unit = self.factor()
            return (Node("neg", children=[node]) if sign == "-" else node), unit
        return self.power()

    def power(self):
        node, unit = self.atom()
        if self.peek().kind == "pow":
            self.position += 1
            exponent = self.exponent()
            if node.kind == "num" and node.value != 10:
                # In "28 × 831.1^(-0.55)" the exponent is a stated constant, not a rounded intermediate.
                for literal in exponent.literals():
                    literal.half = 0.0
            node = Node("**", children=[node, exponent])
            unit = unit or self.unit()
        return node, unit

    def exponent(self) -> Node:
        """An exponent carries no unit and must not swallow the unit that follows it."""
        token = self.peek()
        if token.kind == "op" and token.value in "+-":
            self.position += 1
            inner = self.exponent()
            return Node("neg", children=[inner]) if token.value == "-" else inner
        if token.value == "(":
            self.position += 1
            node, unit = self.expression()
            if unit or self.peek().value != ")":
                raise Unreadable("exponent")
            self.position += 1
            return node
        if token.kind == "num":
            self.position += 1
            return Node("num", float(token.value))
        raise Unreadable("exponent")

    def atom(self):
        token = self.peek()
        if token.kind == "num":
            self.position += 1
            digits = re.sub(r"[eE].*", "", token.value)
            scale = float("1" + token.value[len(digits):]) if len(digits) < len(token.value) else 1.0
            if "." in digits:
                half = 0.5 * 10 ** -len(digits.split(".")[1]) * scale
            else:
                half = 0.5 * scale if float(digits) >= 100 and not digits.endswith("0") else 0.0
            if self.peek().value == "…" and not self.peek().spaced:
                self.position += 1
                half *= 2.0
            node = Node("num", float(token.value), half=half)
            divisor = self.position > 1 and self.tokens[self.position - 2].value == "/"
            if divisor and not self.strict and self.peek().kind == "const" and not self.peek().spaced:
                self.position += 1
                node = Node("*", children=[node, Node("num", math.pi)])
            if (self.peek().value == "*" and self.peek(1).value == "10" and self.peek(2).kind == "pow"
                    and not (divisor and self.strict)):
                mark = self.position
                self.position += 3
                try:
                    power = value_and_allowance(self.exponent())
                    if power is None or power[0] != int(power[0]) or abs(power[0]) > 300:
                        raise Unreadable("power of ten")
                    node = Node("num", node.value * 10.0 ** power[0], half=node.half * 10.0 ** power[0])
                except Unreadable:
                    self.position = mark
            return node, "" if self.peek().kind == "pow" else self.unit()
        if token.kind == "const" or (token.kind == "word" and token.value == "pi"):
            self.position += 1
            return Node("num", math.pi), ""
        if token.value == "(":
            self.position += 1
            node, unit = self.expression()
            if self.peek().value != ")":
                raise Unreadable("unclosed group")
            self.position += 1
            return node, unit or ("" if self.peek().kind == "pow" else self.unit())
        if token.kind == "word" and token.value == "e" and self.peek(1).kind == "pow":
            self.position += 2
            return Node("call", math.exp, [self.exponent()]), ""
        if token.kind == "word" and token.value in FUNCTIONS:
            return self.call(token.value)
        raise Unreadable(token.value)

    def call(self, name: str):
        self.position += 1
        function, exponent = FUNCTIONS[name], None
        if self.peek().kind == "pow":
            self.position += 1
            exponent = self.exponent()
            value = value_and_allowance(exponent)
            if name in INVERSES and value and value[0] == -1:
                function, exponent, name = INVERSES[name], None, "inverse"
        argument, unit = self.atom()
        if name in FORWARD_TRIG and unit in ("°", "deg"):
            argument = Node("*", children=[argument, Node("num", math.pi / 180)])
        elif unit and unit != "rad" and name not in ("sqrt", "abs"):
            raise Unreadable("function of a dimensional quantity")
        # ``half`` marks a call whose reading is ambiguous: "log" without a base, or trigonometry without an angle unit.
        node = Node("call", function, [argument], half=float(name == "log" or (name in FORWARD_TRIG and not unit)))
        if exponent is not None:
            node = Node("**", children=[node, exponent])
        written = ("sqrt " + unit if unit and name == "sqrt" else "") or self.unit()
        return node, written or ("rad" if function in INVERSE_TRIG else "")

    def unit_word(self, offset: int = 0) -> bool:
        token = self.peek(offset)
        return token.kind == "word" and token.value in UNITS and (token.spaced or len(token.value) > 1 or offset > 0)

    def unit_power(self) -> str:
        if self.peek().kind != "pow":
            return ""
        mark = self.position
        self.position += 1
        try:
            value = value_and_allowance(self.exponent())
        except Unreadable:
            value = None
        if value is None:
            self.position = mark
            return ""
        return f"^{value[0]:g}"

    def unit(self) -> str:
        """Consume a trailing unit such as ``mg``, ``W/(m*K)`` or ``s**(-1)``."""
        label = ""
        if self.peek().kind == "pct":
            label = self.peek().value
            self.position += 1
            if label == "°" and self.peek().value in ("C", "F"):
                label += self.peek().value
                self.position += 1
            label += self.unit_power()
        elif self.unit_word():
            label = self.peek().value
            self.position += 1
            label += self.unit_power()
        else:
            return ""
        while True:
            token = self.peek()
            if token.kind == "op" and token.value in "*/" and self.unit_word(1):
                label += token.value + self.peek(1).value
                self.position += 2
                label += self.unit_power()
            elif token.value == "/" and self.peek(1).value == "(" and self.unit_word(2):
                mark, depth = self.position, 0
                body = ""
                self.position += 1
                while self.peek().kind != "end":
                    current = self.peek()
                    if current.kind == "word" and current.value not in UNITS or current.kind in ("eq", "other"):
                        break
                    depth += {"(": 1, ")": -1}.get(current.value, 0)
                    body += current.value
                    self.position += 1
                    if depth == 0:
                        break
                if depth:
                    self.position = mark
                    return label
                label += "/" + body
            else:
                return label


def is_boundary(token: Token, side: str) -> bool:
    if token.kind in ("end", "eq"):
        return True
    if token.kind == "other":
        return token.value in BOUNDARY
    if token.kind == "op":
        return token.value == "(" if side == "left" else token.value == ")" or (token.value == "(" and token.spaced)
    if token.kind != "word" or token.value in FUNCTIONS or token.value == "pi":
        return False
    return token.value in CONNECTORS or (
        bool(NATURAL_WORD.fullmatch(token.value)) and token.value not in UNITS and token.value != "cis")


@dataclass
class Side:
    text: str
    unit: str
    node: Node


def _parse(tokens, start, strict=False):
    parser = Parser(tokens, start, strict)
    node, unit = parser.expression()
    return node, unit, parser.position


def _starts_expression(tokens, begin: int) -> bool:
    """Reject "f(3) = …", "x - 1 = …" and a bare "row 2 = …", which name something instead of computing it."""
    token = tokens[begin]
    if not (token.kind in ("num", "const") or (token.kind == "op" and token.value in "(-")
            or (token.kind == "word" and (token.value in FUNCTIONS or token.value in ("e", "pi")))):
        return False
    if not begin:
        return True
    previous = tokens[begin - 1]
    if not is_boundary(previous, "left"):
        return False
    if previous.kind == "word" and previous.value not in CONNECTORS:
        if token.kind == "word" and not re.search("[aeiouyAEIOUY]", previous.value):
            return False  # "mgr sin(0.6)" is a product of symbols
        earlier = begin - 1
        while earlier >= 0 and tokens[earlier].kind == "word":
            earlier -= 1
        if earlier >= 0 and tokens[earlier].kind == "op" and tokens[earlier].value in "*/+-":
            return False  # "14.6 nM * free ligand 34.6 nM" started before the words
    return not (token.kind == "op" and previous.kind == "word") or (previous.value in CONNECTORS and token.spaced)


def _is_plain(node: Node) -> bool:
    return node.kind == "num" or (node.kind == "neg" and node.children[0].kind == "num")


def _source(text, tokens, start, end):
    stop = tokens[end].start if end < len(tokens) else len(text)
    return re.sub(r"\s+", " ", text[tokens[start].start:stop]).strip()


def equations(text: str):
    """Yield (left, right, approximate) for every equation whose two sides are both plain numbers."""
    tokens = tokenise(text)
    for index, token in enumerate(tokens):
        if token.kind != "eq":
            continue
        try:
            node, unit, end = _parse(tokens, index + 1)
        except Unreadable:
            continue
        following = tokens[end] if end < len(tokens) else Token("end", "", -1, True)
        if not is_boundary(following, "right"):
            continue
        if following.value == "(" and tokens[end + 1:] and not unit and (
            tokens[end + 1].kind in ("num", "const") or tokens[end + 1].value in FUNCTIONS
        ):
            continue  # "1.40 (1.600)" may be a product or a remark
        right = Side(_source(text, tokens, index + 1, end), unit, node)
        start = index - 1
        while start >= 0 and index - start < 90 and tokens[start].kind != "eq" and tokens[start].value not in (";", "\n"):
            start -= 1
        for begin in range(max(start, 0), index):
            if not _starts_expression(tokens, begin):
                continue
            try:
                node, unit, end = _parse(tokens, begin)
            except Unreadable:
                continue
            if end == index:
                written = _source(text, tokens, begin, index)
                if (_is_plain(node) and not (begin and tokens[begin - 1].kind == "eq")) or re.fullmatch(r"e\*\*\(?2\)?", written):
                    break  # a lone number is a label, and a lone "e²" is a variance component
                lefts = [Side(written, unit, node)]
                try:
                    node, unit, end = _parse(tokens, begin, strict=True)
                    if end == index:
                        lefts.append(Side(written, unit, node))
                except Unreadable:
                    pass
                yield lefts, right, token.value == "≈"
                break


def numbers(text: str):
    """Yield every value a reader could take from the text, including spelled-out small integers."""
    tokens = tokenise(text)
    for index, token in enumerate(tokens):
        if token.kind == "word":
            value = NUMBER_WORDS.get(token.value.lower())
            if value is not None:
                yield float(value), 0.0, ""
        if token.kind not in ("num", "const") and token.value not in ("(", "-", "e", "pi") and token.value not in FUNCTIONS:
            continue
        try:
            node, unit, _ = _parse(tokens, index)
        except Unreadable:
            continue
        for reading in READINGS:
            result = value_and_allowance(node, *reading)
            if result:
                yield result[0], result[1], unit


def convertible(left: float, right: float, units: str, relative: float) -> bool:
    """True when two values differ only by a power of ten or by a conversion that the written units call for."""
    if left * right <= 0:
        return False
    factors = {1.0}.union(*(factors for pattern, factors in CONVERSIONS if pattern.search(units)))
    if DEGREE.search(units):
        factors |= {180 / math.pi, 60, 3600}
    for ratio in (left / right, right / left):
        for factor in factors:
            exponent = math.log10(ratio / factor)
            if abs(10 ** (exponent - round(exponent)) - 1) <= relative + 2e-4 and (factor != 1 or round(exponent) != 0):
                return True
    return False


def disagreement(lefts: list[Side], right: Side, approximate: bool):
    """Return the smallest relative disagreement over every fair reading, or None when one reading agrees."""
    gaps = [_disagreement(left, right, approximate) for left in lefts]
    return None if None in gaps else min(gaps)


def _disagreement(left: Side, right: Side, approximate: bool):
    """Return the relative disagreement when display rounding and unit conversion cannot explain it."""
    best = None
    for reading in READINGS:
        first, second = value_and_allowance(left.node, *reading), value_and_allowance(right.node, *reading)
        if first is None or second is None:
            return None
        gap, shown = abs(first[0] - second[0]), second[1]
        whole = re.match(r"[-+]?\s*(\d+)(?![\d.])", right.text)
        if whole and _is_plain(right.node):
            digits = whole.group(1)
            zeros = min(len(digits) - len(digits.rstrip("0")), max(len(digits) - 2, 0))
            shown = max(shown, 0.51 * 10 ** zeros)
        if approximate:
            shown = max(shown, 0.03 * abs(second[0]))
        # Correct rounding of every displayed number cannot move the two sides further apart than this.
        if gap <= (first[1] + shown) + 1e-9 * max(1.0, abs(first[0])):
            return None
        if left.unit != right.unit:
            relative = 2 * min(first[1] / max(abs(first[0]), 1e-300) + shown / max(abs(second[0]), 1e-300), 0.15)
            units = f"{left.unit} {right.unit}"
            if {60.0, 3600.0, 24.0, 86400.0} & {literal.value for side in (left, right) for literal in side.node.literals()}:
                units += " h"  # an explicit time conversion is under way
            if convertible(first[0], second[0], units, relative):
                return None
            if {"K", "°C"} == {left.unit, right.unit} and abs(gap - 273.15) <= 2 * (first[1] + shown) + 0.16:
                return None
            if right.unit.startswith("dB") and first[0] > 0 and any(
                abs(factor * math.log10(first[0]) - second[0]) <= 2 * shown + 0.05 for factor in (10, 20, -10, -20)
            ):
                return None
            if re.fullmatch(r"\W*[A-Za-z]|mg", left.unit):
                return None  # "sqrt(6) L = 54 cm" and "(1/4) mg = 12 N" use the letters as symbols
        relative = gap / max(abs(second[0]), 1e-300)
        best = relative if best is None else min(best, relative)
    return best


SHARE = re.compile(r"\b(\w+) (?:out )?of (?:the )?(\w+)\b")


def shares(text: str):
    """Yield the fraction meant by "six of eight" or "18 out of 20"."""
    for match in SHARE.finditer(text.lower()):
        top, bottom = (NUMBER_WORDS.get(word, int(word) if word.isdigit() else None) for word in match.groups())
        if top is not None and bottom:
            yield top / bottom


def key_reached(solution: str, answer: float, tolerance: float, key_unit: str = "") -> bool:
    for value, allowance, unit in numbers(solution):
        margin = max(tolerance, 1e-9 * max(1.0, abs(answer))) * 1.0001 + allowance
        if abs(value - answer) <= margin or (
                value and answer and convertible(value, answer, f"{unit} {key_unit}", min(margin / abs(answer), 0.02))):
            return True
    return any(abs(value - answer) <= max(tolerance, 5e-4 * abs(answer)) for value in shares(solution))


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def learner_texts(courses: Path = COURSES):
    """Yield (course, location, text, answer, tolerance); answer is None except for numeric items."""
    for manifest in sorted(courses.glob("*/course.json")):
        base, course = manifest.parent, manifest.parent.name
        for bank in sorted((base / "question-banks").glob("*.json")):
            document = load(bank)
            for question in document.get("questions", []) if isinstance(document, dict) else []:
                versions = [("", question)]
                versions += [(f"[{item['id']}]", item) for item in (question.get("randomization") or {}).get("variants") or []]
                for tag, version in versions:
                    feedback, spec = version.get("feedback") or {}, version.get("solution_spec") or {}
                    numeric = question.get("type") == "numeric" and isinstance(spec.get("answer"), (int, float))
                    where = f"{question['id']}{tag}"
                    yield (course, f"{where} solution", normalise(feedback.get("solution") or ""),
                           spec["answer"] if numeric else None, spec.get("tolerance") or 0.0)
                    yield course, f"{where} hint", normalise(feedback.get("hint") or ""), None, 0.0
            for card in document.get("cards", []) if isinstance(document, dict) else []:
                for side in ("front", "back", "prompt", "answer", "explanation"):
                    if isinstance(card.get(side), str):
                        yield course, f"card {card.get('id')} {side}", normalise(card[side]), None, 0.0
        for objective in load(manifest).get("lesson_objectives", []):
            if isinstance(objective.get("worked_example"), str):
                yield course, f"objective {objective.get('id')}", normalise(objective["worked_example"]), None, 0.0
        for folder in ("modules", "assignments", "labs"):
            for page in sorted((base / folder).glob("*.md")):
                yield course, f"{folder}/{page.name}", normalise(markdown_to_plain(page.read_text(encoding="utf-8"))), None, 0.0


def _round_sig(value: float, digits: int) -> float:
    if value == 0:
        return 0.0
    return round(value, -int(math.floor(math.log10(abs(value)))) + digits - 1)


def audit_question_specs(courses: Path = COURSES) -> list[dict]:
    """Check numeric tolerances (4-sig-fig acceptance unless precision is stated) and truncated hints."""
    findings = []
    for manifest in sorted(courses.glob("*/course.json")):
        base, course = manifest.parent, manifest.parent.name
        bank_path = base / "question-banks" / "practice.json"
        if not bank_path.is_file():
            continue
        document = load(bank_path)
        for question in document.get("questions", []) if isinstance(document, dict) else []:
            versions = [("", question)]
            versions += [(f"[{item['id']}]", item) for item in (question.get("randomization") or {}).get("variants") or []]
            for tag, version in versions:
                where = f"{question['id']}{tag}"
                feedback = version.get("feedback") or {}
                hint = (feedback.get("hint") or "").strip()
                solution = (feedback.get("solution") or "").strip()
                if hint.endswith(".") and solution.startswith(hint) and len(solution) > len(hint) and solution[len(hint)].isdigit():
                    findings.append({"kind": "hint", "course": course, "location": f"{where} hint",
                                     "detail": f"hint appears truncated at a decimal point: {hint[-40:]!r}",
                                     "evaluates_to": None, "relative_gap": None})
                spec = version.get("solution_spec") or {}
                prompt = version.get("prompt") or question.get("prompt") or ""
                rf_map = {f["id"]: f.get("prompt", "") for f in (version.get("response_fields") or question.get("response_fields") or [])}
                specs = [("", spec)] if question.get("type") == "numeric" else [
                    (f["id"], f) for f in (spec.get("field_specs") or []) if f.get("type") == "numeric"
                ]
                for fid, item in specs:
                    answer = item.get("answer")
                    if not isinstance(answer, (int, float)) or isinstance(answer, bool) or answer == 0:
                        continue
                    tol = float(item.get("tolerance") or 0.0) + float(item.get("relative_tolerance") or 0.0) * abs(float(answer))
                    loc = f"{where}{'.' + fid if fid else ''}"
                    if not float(answer).is_integer() and not item.get("significant_figures"):
                        full_prompt = f"{prompt} {rf_map.get(fid, '')}"
                        if not PRECISION_WORDING.search(full_prompt):
                            r4 = _round_sig(float(answer), 4)
                            if abs(r4 - float(answer)) > tol * (1.0 + 1e-9) + 1e-15:
                                findings.append({"kind": "tolerance", "course": course, "location": loc,
                                                 "detail": f"key {answer} ± {tol} rejects 4-sig-fig rounding {r4} without stated precision",
                                                 "evaluates_to": r4, "relative_gap": None})
    return findings


def audit(courses: Path = COURSES):
    findings, totals = [], Counter()
    for course, location, text, answer, tolerance in learner_texts(courses):
        totals["texts"] += 1
        for lefts, right, approximate in equations(text):
            totals["equations"] += 1
            gap = disagreement(lefts, right, approximate)
            if gap is not None:
                left = lefts[0]
                shown = value_and_allowance(left.node)
                findings.append({"kind": "equation", "course": course, "location": location,
                                 "detail": f"{left.text} {'≈' if approximate else '='} {right.text}",
                                 "evaluates_to": float(f"{shown[0]:.6g}"), "relative_gap": float(f"{gap:.3g}")})
        if answer is not None:
            totals["numeric_keys"] += 1
            if not key_reached(text, float(answer), float(tolerance)):
                findings.append({"kind": "key", "course": course, "location": location,
                                 "detail": f"stored key {answer} ± {tolerance} is not reached by the worked solution",
                                 "evaluates_to": None, "relative_gap": None})
    findings.extend(audit_question_specs(courses))
    return findings, totals


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 when a finding is not a recorded exception")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.add_argument("--course", help="limit the printed findings to one course id")
    options = parser.parse_args(argv)
    findings, totals = audit()
    recorded = {(item["course"], item["location"], item["detail"]) for item in load(EXCEPTIONS)["exceptions"]} \
        if EXCEPTIONS.is_file() else set()
    seen = {(item["course"], item["location"], item["detail"]) for item in findings}
    fresh = [item for item in findings if (item["course"], item["location"], item["detail"]) not in recorded]
    if options.course:
        fresh = [item for item in fresh if item["course"] == options.course]
    if options.json:
        print(json.dumps({"totals": totals, "findings": fresh}, ensure_ascii=False, indent=1))
    else:
        for item in fresh:
            note = f" (left side is {item['evaluates_to']}, off by {item['relative_gap']:.2%})" if item["kind"] == "equation" else ""
            print(f"{item['kind']}: {item['course']} | {item['location']} | {item['detail']}{note}")
        print(f"Checked {totals['equations']} equations and {totals['numeric_keys']} numeric keys in {totals['texts']} texts: "
              f"{len(fresh)} unexplained finding(s), {len(recorded & seen)} recorded exception(s).")
    stale = sorted(recorded - seen)
    for course, location, detail in stale:
        print(f"stale exception: {course} | {location} | {detail}", file=sys.stderr)
    return 1 if options.check and (fresh or stale) else 0


if __name__ == "__main__":
    raise SystemExit(main())
