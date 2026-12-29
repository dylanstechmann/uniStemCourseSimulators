"""Bounded rational-expression parsing and equivalence checks for practice items.

Learner text is parsed with Python's AST only as a syntax tree. No Python source
is evaluated, and only arithmetic nodes from the small allowlist below become
SymPy expressions.
"""

from __future__ import annotations

import ast
import math
import re
from dataclasses import dataclass

import sympy as sp


class SymbolicExpressionError(ValueError):
    """The expression or authored symbolic specification is outside policy."""


MAX_EXPRESSION_LENGTH = 256
MAX_AST_NODES = 64
MAX_AST_DEPTH = 14
MAX_VARIABLES = 8
MAX_TERMS = 128
MAX_DEGREE = 64
MAX_ABS_EXPONENT = 8
MAX_OPERATIONS = 512
MAX_COEFFICIENT_BITS = 256
MAX_RING_TERMS = 256
MAX_CROSS_PRODUCT_TERMS = 2048

_VARIABLE = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,31}$")
_INTEGER = re.compile(r"^\d{1,18}$")
_DECIMAL = re.compile(r"^(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")
_DECIMAL_EXPONENT = re.compile(r"[eE]([+-]?\d+)$")
_ASSUMPTIONS = {"real", "positive", "nonnegative", "nonzero", "integer"}
_IRRATIONAL_BASES = (
    1.618033988749895,   # phi
    1.4142135623730951,  # sqrt(2)
    1.7320508075688772,  # sqrt(3)
    2.23606797749979,    # sqrt(5)
    2.6457513110645907,  # sqrt(7)
    2.718281828459045,   # e
    3.141592653589793,   # pi
    1.324717957244746,   # plastic constant
)
_IMAG_OFFSETS = (
    0.0,
    0.0,
    0.3141592653589793,
    -0.2718281828459045,
    0.4142135623730951,
    -0.17320508075688772,
)


@dataclass(frozen=True)
class _RationalBudget:
    numerator_terms: int
    denominator_terms: int
    numerator_degree: int
    denominator_degree: int
    numerator_coeff_bits: float = 0.0
    denominator_coeff_bits: float = 0.0


def _int_log2(value: int) -> float:
    magnitude = abs(value)
    if magnitude <= 1:
        return 0.0
    return math.log2(magnitude)


def _log2_sum(left: float, right: float) -> float:
    hi, lo = (left, right) if left >= right else (right, left)
    diff = hi - lo
    if diff >= 53.0:
        return hi
    return hi + math.log2(1.0 + 2.0 ** (-diff))


def _mult_bits(left_bits: float, left_terms: int, right_bits: float, right_terms: int) -> float:
    overlap = min(left_terms, right_terms)
    return left_bits + right_bits + (math.log2(overlap) if overlap > 1 else 0.0)


def _pow_bits(bits: float, terms: int, magnitude: int) -> float:
    if magnitude == 0:
        return 0.0
    if magnitude == 1:
        return bits
    return magnitude * bits + (magnitude * math.log2(terms) if terms > 1 else 0.0)


def _bounded(value: _RationalBudget) -> _RationalBudget:
    if (
        value.numerator_terms > MAX_TERMS
        or value.denominator_terms > MAX_TERMS
        or value.numerator_degree > MAX_DEGREE
        or value.denominator_degree > MAX_DEGREE
    ):
        raise SymbolicExpressionError("Expression exceeds the symbolic complexity limits")
    if (
        value.numerator_coeff_bits >= MAX_COEFFICIENT_BITS
        or value.denominator_coeff_bits >= MAX_COEFFICIENT_BITS
    ):
        raise SymbolicExpressionError("Numeric coefficient exceeds the symbolic complexity limits")
    return value


def _depth(node: ast.AST) -> int:
    children = list(ast.iter_child_nodes(node))
    return 1 + max((_depth(child) for child in children), default=0)


def _power_terms(terms: int, exponent: int) -> int:
    if exponent == 0:
        return 1
    return math.comb(terms + exponent - 1, exponent)


def _power_would_exceed_bits(value: sp.Rational, magnitude: int) -> bool:
    if magnitude == 0:
        return False
    numerator = abs(int(value.p))
    denominator = int(value.q)
    if numerator >= 2 and (numerator.bit_length() - 1) * magnitude + 1 > MAX_COEFFICIENT_BITS:
        return True
    if denominator >= 2 and (denominator.bit_length() - 1) * magnitude + 1 > MAX_COEFFICIENT_BITS:
        return True
    return False


def _check_pow_atoms(expr: sp.Expr, magnitude: int) -> None:
    """Reject constant or nested-power bases whose coefficients would exceed MAX_COEFFICIENT_BITS."""
    if magnitude == 0:
        return
    if isinstance(expr, sp.Rational):
        if _power_would_exceed_bits(expr, magnitude):
            raise SymbolicExpressionError("Numeric coefficient exceeds the symbolic complexity limits")
        return
    if isinstance(expr, sp.Pow) and isinstance(expr.exp, sp.Integer):
        inner_magnitude = abs(int(expr.exp))
        if inner_magnitude > 0:
            _check_pow_atoms(expr.base, inner_magnitude * magnitude)
        return
    for arg in expr.args:
        _check_pow_atoms(arg, magnitude)


def _check_coefficients(expr: sp.Expr) -> None:
    """Enforce the MAX_COEFFICIENT_BITS ceiling on all rational atoms and folded powers."""
    for atom in expr.atoms(sp.Number):
        if isinstance(atom, sp.Rational) and (
            abs(int(atom.p)).bit_length() > MAX_COEFFICIENT_BITS
            or int(atom.q).bit_length() > MAX_COEFFICIENT_BITS
        ):
            raise SymbolicExpressionError("Numeric coefficient exceeds the symbolic complexity limits")
    for pow_node in expr.atoms(sp.Pow):
        if isinstance(pow_node.exp, sp.Integer):
            magnitude = abs(int(pow_node.exp))
            if magnitude > 1:
                _check_pow_atoms(pow_node.base, magnitude)


def _literal_exponent(node: ast.AST, source: str) -> int:
    sign = 1
    value = node
    if isinstance(value, ast.UnaryOp) and isinstance(value.op, (ast.UAdd, ast.USub)):
        sign = -1 if isinstance(value.op, ast.USub) else 1
        value = value.operand
    if not isinstance(value, ast.Constant) or type(value.value) is not int:
        raise SymbolicExpressionError("Exponent must be a small integer literal")
    token = ast.get_source_segment(source, value)
    if token is None or not _INTEGER.fullmatch(token):
        raise SymbolicExpressionError("Exponent must be a small integer literal")
    exponent = sign * int(token)
    if abs(exponent) > MAX_ABS_EXPONENT:
        raise SymbolicExpressionError("Exponent exceeds the symbolic complexity limits")
    return exponent


def _validate_spec(variables: object, assumptions: object) -> dict[str, sp.Symbol]:
    if (
        not isinstance(variables, list)
        or not 1 <= len(variables) <= MAX_VARIABLES
        or any(not isinstance(name, str) or not _VARIABLE.fullmatch(name) for name in variables)
        or len(set(variables)) != len(variables)
    ):
        raise SymbolicExpressionError("Authored variables must be 1–8 unique simple names")
    if not isinstance(assumptions, dict) or len(assumptions) > len(variables):
        raise SymbolicExpressionError("Authored assumptions must map declared variables to supported flags")
    if set(assumptions) - set(variables):
        raise SymbolicExpressionError("Assumptions may only reference declared variables")

    symbols: dict[str, sp.Symbol] = {}
    try:
        for name in variables:
            flags = assumptions.get(name, {})
            if (
                not isinstance(flags, dict)
                or len(flags) > len(_ASSUMPTIONS)
                or set(flags) - _ASSUMPTIONS
                or any(type(value) is not bool for value in flags.values())
            ):
                raise SymbolicExpressionError("An authored variable assumption is invalid")
            symbols[name] = sp.Symbol(name, **flags)
    except (TypeError, ValueError) as exc:
        if isinstance(exc, SymbolicExpressionError):
            raise
        raise SymbolicExpressionError("Authored variable assumptions are inconsistent") from exc
    return symbols


def parse_expression(source: str, symbols: dict[str, sp.Symbol]) -> sp.Expr:
    """Parse a bounded arithmetic expression without evaluating learner code."""
    if not isinstance(source, str) or not source.strip() or len(source) > MAX_EXPRESSION_LENGTH:
        raise SymbolicExpressionError("Expression must contain 1–256 characters")
    if sum(character.isdigit() for character in source) > 96:
        raise SymbolicExpressionError("Expression contains too many numeric digits")
    # Caret is conventional exponent notation for learners but Python assigns
    # it bitwise-XOR precedence. Normalize it before syntax parsing so sums and
    # products retain ordinary mathematical precedence.
    source = source.replace("^", "**")
    try:
        tree = ast.parse(source, mode="eval")
    except (SyntaxError, ValueError, RecursionError) as exc:
        raise SymbolicExpressionError("Expression syntax is not supported") from exc
    nodes = list(ast.walk(tree))
    if len(nodes) > MAX_AST_NODES or _depth(tree) > MAX_AST_DEPTH:
        raise SymbolicExpressionError("Expression exceeds the symbolic complexity limits")

    def visit(node: ast.AST) -> tuple[sp.Expr, _RationalBudget]:
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise SymbolicExpressionError("Only finite decimal or integer constants are supported")
            token = ast.get_source_segment(source, node)
            if token is None:
                raise SymbolicExpressionError("Numeric literal could not be read")
            if type(node.value) is int and _INTEGER.fullmatch(token):
                number = sp.Integer(token)
            elif type(node.value) is float and _DECIMAL.fullmatch(token):
                exponent = _DECIMAL_EXPONENT.search(token)
                if exponent and abs(int(exponent.group(1))) > 12:
                    raise SymbolicExpressionError("Decimal exponent exceeds the symbolic complexity limits")
                number = sp.Rational(token)
            else:
                raise SymbolicExpressionError("Only ordinary base-10 numeric literals are supported")
            budget = _bounded(_RationalBudget(
                1, 1, 0, 0, _int_log2(int(number.p)), _int_log2(int(number.q))
            ))
        elif isinstance(node, ast.Name):
            if node.id not in symbols:
                raise SymbolicExpressionError("Expression uses an undeclared variable")
            number = symbols[node.id]
            budget = _RationalBudget(1, 1, 1, 0, 0.0, 0.0)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            number, budget = visit(node.operand)
            if isinstance(node.op, ast.USub):
                number = -number
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.BitXor)):
            left, a = visit(node.left)
            if isinstance(node.op, (ast.Pow, ast.BitXor)):
                exponent = _literal_exponent(node.right, source)
                magnitude = abs(exponent)
                _check_pow_atoms(left, magnitude)
                if exponent >= 0:
                    budget = _bounded(_RationalBudget(
                        _power_terms(a.numerator_terms, magnitude),
                        _power_terms(a.denominator_terms, magnitude),
                        a.numerator_degree * magnitude,
                        a.denominator_degree * magnitude,
                        _pow_bits(a.numerator_coeff_bits, a.numerator_terms, magnitude),
                        _pow_bits(a.denominator_coeff_bits, a.denominator_terms, magnitude),
                    ))
                    number = left**exponent
                else:
                    budget = _bounded(_RationalBudget(
                        _power_terms(a.denominator_terms, magnitude),
                        _power_terms(a.numerator_terms, magnitude),
                        a.denominator_degree * magnitude,
                        a.numerator_degree * magnitude,
                        _pow_bits(a.denominator_coeff_bits, a.denominator_terms, magnitude),
                        _pow_bits(a.numerator_coeff_bits, a.numerator_terms, magnitude),
                    ))
                    number = left**exponent
            else:
                right, b = visit(node.right)
                if isinstance(node.op, (ast.Add, ast.Sub)):
                    left_cross = _mult_bits(
                        a.numerator_coeff_bits,
                        a.numerator_terms,
                        b.denominator_coeff_bits,
                        b.denominator_terms,
                    )
                    right_cross = _mult_bits(
                        b.numerator_coeff_bits,
                        b.numerator_terms,
                        a.denominator_coeff_bits,
                        a.denominator_terms,
                    )
                    budget = _bounded(_RationalBudget(
                        a.numerator_terms * b.denominator_terms
                        + b.numerator_terms * a.denominator_terms,
                        a.denominator_terms * b.denominator_terms,
                        max(
                            a.numerator_degree + b.denominator_degree,
                            b.numerator_degree + a.denominator_degree,
                        ),
                        a.denominator_degree + b.denominator_degree,
                        _log2_sum(left_cross, right_cross),
                        _mult_bits(
                            a.denominator_coeff_bits,
                            a.denominator_terms,
                            b.denominator_coeff_bits,
                            b.denominator_terms,
                        ),
                    ))
                    number = left + right if isinstance(node.op, ast.Add) else left - right
                elif isinstance(node.op, ast.Mult):
                    budget = _bounded(_RationalBudget(
                        a.numerator_terms * b.numerator_terms,
                        a.denominator_terms * b.denominator_terms,
                        a.numerator_degree + b.numerator_degree,
                        a.denominator_degree + b.denominator_degree,
                        _mult_bits(
                            a.numerator_coeff_bits,
                            a.numerator_terms,
                            b.numerator_coeff_bits,
                            b.numerator_terms,
                        ),
                        _mult_bits(
                            a.denominator_coeff_bits,
                            a.denominator_terms,
                            b.denominator_coeff_bits,
                            b.denominator_terms,
                        ),
                    ))
                    number = left * right
                else:
                    budget = _bounded(_RationalBudget(
                        a.numerator_terms * b.denominator_terms,
                        a.denominator_terms * b.numerator_terms,
                        a.numerator_degree + b.denominator_degree,
                        a.denominator_degree + b.numerator_degree,
                        _mult_bits(
                            a.numerator_coeff_bits,
                            a.numerator_terms,
                            b.denominator_coeff_bits,
                            b.denominator_terms,
                        ),
                        _mult_bits(
                            a.denominator_coeff_bits,
                            a.denominator_terms,
                            b.numerator_coeff_bits,
                            b.numerator_terms,
                        ),
                    ))
                    number = left / right
        else:
            raise SymbolicExpressionError("Only arithmetic, parentheses, and declared variables are supported")

        if number.has(sp.zoo, sp.oo, -sp.oo, sp.nan, sp.I):
            raise SymbolicExpressionError("Expression is undefined or outside the real rational domain")
        _check_coefficients(number)
        if sp.count_ops(number) > MAX_OPERATIONS:
            raise SymbolicExpressionError("Expression exceeds the symbolic complexity limits")
        return number, budget

    result, _ = visit(tree)
    return result


def prepare_answer(
    expected: object, variables: object, assumptions: object
) -> tuple[dict[str, sp.Symbol], sp.Expr]:
    """Validate and parse the authored answer separately from learner input."""
    if not isinstance(expected, str):
        raise SymbolicExpressionError("Authored expression must be text")
    symbols = _validate_spec(variables, assumptions)
    answer = parse_expression(expected, symbols)
    return symbols, answer


_NUMERIC_UNIT_ROUND = 1e-15


def _eval_numeric(
    expr: sp.Expr, env: dict[sp.Symbol, float | complex]
) -> tuple[float | complex, float]:
    """Evaluate a rational SymPy expression with forward relative-error propagation.

    Returns ``(value, rel_err)`` where ``rel_err`` upper-bounds accumulated float64
    rounding and cancellation amplification. Raises ``ValueError`` when a node
    becomes too ill-conditioned (e.g., catastrophic cancellation in ``Add`` or
    inversion of a near-zero/uncertain denominator) so the caller skips the point
    and falls through to exact ``QQ[vars]`` arithmetic.
    """
    if isinstance(expr, sp.Rational):
        val = int(expr.p) / int(expr.q)
        if abs(val) > 1e150:
            raise OverflowError
        return val, _NUMERIC_UNIT_ROUND
    if isinstance(expr, sp.Symbol):
        return env[expr], 0.0
    if isinstance(expr, sp.Add):
        acc: float | complex = 0.0
        abs_err = 0.0
        for arg in expr.args:
            sub_val, sub_err = _eval_numeric(arg, env)
            acc = acc + sub_val
            sub_mag = abs(sub_val)
            abs_err += sub_mag * (sub_err + _NUMERIC_UNIT_ROUND)
            if abs(acc) > 1e150 or abs_err > 1e150:
                raise OverflowError
        acc_mag = abs(acc)
        abs_err += acc_mag * _NUMERIC_UNIT_ROUND
        if acc_mag == 0.0:
            if abs_err > 0.0:
                raise ValueError("ill-conditioned zero sum")
            return 0.0, 0.0
        rel_err = abs_err / acc_mag
        if not math.isfinite(rel_err) or rel_err > 1e-6:
            raise ValueError("catastrophic cancellation in sum")
        return acc, rel_err
    if isinstance(expr, sp.Mul):
        acc = 1.0
        rel_err = 0.0
        for arg in expr.args:
            sub_val, sub_err = _eval_numeric(arg, env)
            acc = acc * sub_val
            if abs(acc) > 1e150:
                raise OverflowError
            rel_err = rel_err + sub_err + _NUMERIC_UNIT_ROUND
            if not math.isfinite(rel_err) or rel_err > 1e-6:
                raise ValueError("ill-conditioned product")
        return acc, rel_err
    if isinstance(expr, sp.Pow) and isinstance(expr.exp, sp.Integer):
        base, sub_err = _eval_numeric(expr.base, env)
        exp = int(expr.exp)
        if exp == 0:
            return 1.0, 0.0
        abs_base = abs(base)
        if exp < 0 and (abs_base < 1e-12 or sub_err > 1e-9):
            raise ZeroDivisionError
        val = base**exp
        abs_val = abs(val)
        if abs_val > 1e150:
            raise OverflowError
        rel_err = abs(exp) * (sub_err + _NUMERIC_UNIT_ROUND)
        if not math.isfinite(rel_err) or rel_err > 1e-6:
            raise ValueError("ill-conditioned power")
        return val, rel_err
    raise SymbolicExpressionError("Unsupported symbolic node")


def _numeric_precheck_disagrees(
    learner: sp.Expr, expected: sp.Expr, used_symbols: list[sp.Symbol]
) -> bool:
    """Fast multi-point numeric check across 6 deterministic irrational/complex points.

    Returns True only when a well-conditioned evaluation point proves ``learner != expected``.
    Skips points with division by zero, overflow, or ill-conditioned floating-point cancellation
    so those expressions fall through to exact ``QQ[vars]`` arithmetic.
    """
    for point_idx, imag_offset in enumerate(_IMAG_OFFSETS):
        env: dict[sp.Symbol, float | complex] = {}
        for var_idx, sym in enumerate(used_symbols):
            real_val = 0.53 + (
                (point_idx + 1) * _IRRATIONAL_BASES[var_idx % len(_IRRATIONAL_BASES)]
                + (var_idx + 1) * _IRRATIONAL_BASES[(point_idx + 3) % len(_IRRATIONAL_BASES)]
            ) % 2.91
            if imag_offset != 0.0:
                env[sym] = complex(real_val, imag_offset * (1.0 + 0.17 * var_idx))
            else:
                env[sym] = real_val
        try:
            a, err_a = _eval_numeric(learner, env)
            b, err_b = _eval_numeric(expected, env)
        except (ZeroDivisionError, OverflowError, ValueError):
            continue
        ca, cb = complex(a), complex(b)
        if not (
            math.isfinite(ca.real)
            and math.isfinite(ca.imag)
            and math.isfinite(cb.real)
            and math.isfinite(cb.imag)
            and math.isfinite(err_a)
            and math.isfinite(err_b)
        ):
            continue
        if err_a > 1e-9 or err_b > 1e-9:
            continue
        abs_a, abs_b = abs(ca), abs(cb)
        error_bound = max(
            1e-6 * max(1.0, abs_a, abs_b),
            100.0 * (abs_a * err_a + abs_b * err_b),
        )
        if abs(ca - cb) > error_bound:
            return True
    return False


def _eval_constant_fraction(expr: sp.Expr) -> tuple[object, object]:
    """Evaluate a symbol-free rational expression as an exact (num, den) pair in QQ."""
    if isinstance(expr, sp.Rational):
        return sp.QQ(int(expr.p), int(expr.q)), sp.QQ(1)
    if isinstance(expr, sp.Add):
        num, den = sp.QQ(0), sp.QQ(1)
        for arg in expr.args:
            n, d = _eval_constant_fraction(arg)
            if den == d:
                num = num + n
            else:
                num = num * d + n * den
                den = den * d
        return num, den
    if isinstance(expr, sp.Mul):
        num, den = sp.QQ(1), sp.QQ(1)
        for arg in expr.args:
            n, d = _eval_constant_fraction(arg)
            num = num * n
            den = den * d
        return num, den
    if isinstance(expr, sp.Pow) and isinstance(expr.exp, sp.Integer):
        n, d = _eval_constant_fraction(expr.base)
        k = int(expr.exp)
        if k == 0:
            return sp.QQ(1), sp.QQ(1)
        if k > 0:
            return n**k, d**k
        if n == 0:
            raise SymbolicExpressionError("Expression is undefined or outside the real rational domain")
        return d ** (-k), n ** (-k)
    raise SymbolicExpressionError("Unsupported symbolic node")


def _check_ring_poly(poly: object) -> None:
    if len(poly) > MAX_RING_TERMS:  # type: ignore[arg-type]
        raise SymbolicExpressionError("Expression exceeds the symbolic complexity limits")
    max_deg = max((sum(monom) for monom in poly.monoms()), default=0)  # type: ignore[attr-defined]
    if max_deg > MAX_DEGREE:
        raise SymbolicExpressionError("Expression exceeds the symbolic complexity limits")


def _to_ring_fraction(
    expr: sp.Expr, ring: object, gen_map: dict[sp.Symbol, object]
) -> tuple[object, object]:
    """Convert a rational SymPy expression to an unreduced (num, den) pair in QQ[vars].

    Avoids ``sp.cancel`` and ``sp.together`` so multivariate polynomial GCD is never invoked.
    """
    if isinstance(expr, sp.Rational):
        return ring(sp.QQ(int(expr.p), int(expr.q))), ring.one  # type: ignore[operator,attr-defined]
    if isinstance(expr, sp.Symbol):
        return gen_map[expr], ring.one  # type: ignore[attr-defined]
    if isinstance(expr, sp.Add):
        num, den = ring.zero, ring.one  # type: ignore[attr-defined]
        for arg in expr.args:
            n, d = _to_ring_fraction(arg, ring, gen_map)
            if den == d:
                num = num + n
            else:
                num = num * d + n * den
                den = den * d
            _check_ring_poly(num)
            _check_ring_poly(den)
        return num, den
    if isinstance(expr, sp.Mul):
        num, den = ring.one, ring.one  # type: ignore[attr-defined]
        for arg in expr.args:
            n, d = _to_ring_fraction(arg, ring, gen_map)
            num = num * n
            den = den * d
            _check_ring_poly(num)
            _check_ring_poly(den)
        return num, den
    if isinstance(expr, sp.Pow) and isinstance(expr.exp, sp.Integer):
        n, d = _to_ring_fraction(expr.base, ring, gen_map)
        k = int(expr.exp)
        if k == 0:
            return ring.one, ring.one  # type: ignore[attr-defined]
        if k > 0:
            res_n, res_d = n**k, d**k
        else:
            if n == ring.zero:  # type: ignore[attr-defined]
                raise SymbolicExpressionError(
                    "Expression is undefined or outside the real rational domain"
                )
            res_n, res_d = d ** (-k), n ** (-k)
        _check_ring_poly(res_n)
        _check_ring_poly(res_d)
        return res_n, res_d
    raise SymbolicExpressionError("Unsupported symbolic node")


def matches_expected(response: str, symbols: dict[str, sp.Symbol], expected: sp.Expr) -> bool:
    """Parse one learner expression and compare it via fast numeric pre-check + GCD-free ring math."""
    learner = parse_expression(response, symbols)
    used_symbols = sorted(learner.free_symbols | expected.free_symbols, key=lambda sym: sym.name)
    if not used_symbols:
        pl, ql = _eval_constant_fraction(learner)
        pe, qe = _eval_constant_fraction(expected)
        if ql == 0 or qe == 0:
            raise SymbolicExpressionError("Expression is undefined or outside the real rational domain")
        return bool(pl * qe == pe * ql)

    if _numeric_precheck_disagrees(learner, expected, used_symbols):
        return False

    ring, *gens = sp.ring(used_symbols, sp.QQ)
    gen_map = dict(zip(used_symbols, gens))
    pl, ql = _to_ring_fraction(learner, ring, gen_map)
    pe, qe = _to_ring_fraction(expected, ring, gen_map)
    if ql == ring.zero or qe == ring.zero:
        raise SymbolicExpressionError("Expression is undefined or outside the real rational domain")
    if ql == qe:
        return bool(pl == pe)
    if ql == -qe:
        return bool(pl == -pe)
    if len(pl) * len(qe) + len(pe) * len(ql) > MAX_CROSS_PRODUCT_TERMS:
        raise SymbolicExpressionError("Expression exceeds the symbolic complexity limits")
    return bool((pl * qe - pe * ql) == ring.zero)


def equivalent(response: str, expected: str, variables: object, assumptions: object) -> bool:
    """Return rational-function equivalence without invoking multivariate polynomial GCD."""
    symbols, answer = prepare_answer(expected, variables, assumptions)
    return matches_expected(response, symbols, answer)
