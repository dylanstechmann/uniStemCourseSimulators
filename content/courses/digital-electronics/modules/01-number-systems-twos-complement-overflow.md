# Positional Number Systems, Two's Complement Arithmetic, and Overflow Bounds

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Positional Representation and Radix Conversion

Digital systems encode discrete quantities using finite strings of binary digits (bits). For an $N$-bit unsigned integer $b_{N-1} b_{N-2} \dots b_1 b_0$ in radix $r = 2$, the represented integer value is the positional weighted sum:

$$U(B) = \sum_{i=0}^{N-1} b_i\,2^i, \qquad U(B) \in [0,\; 2^N - 1].$$

Because binary strings grow unwieldy beyond eight bits, engineers group bits into base-$16$ hexadecimal nibbles ($4$ bits per digit, $0\text{–}9$ and $\text{A–F}$) or base-$8$ octal digits ($3$ bits per digit). Conversion between binary and hexadecimal requires zero arithmetic multiplication because $16 = 2^4$: each 4-bit aligned group maps bijectively to one hex symbol. Fixed-point binary numbers generalize the positional sum to negative exponents $i = -F, \dots, -1$ after an implicit binary point, scaling integers by $2^{-F}$ while preserving identical integer adder hardware. Binary-coded decimal (BCD) instead encodes each decimal digit $0\text{–}9$ separately in four bits, sacrificing storage efficiency ($10^k$ states in $4k$ bits instead of $16^k$) to avoid base-$10$ rounding errors in decimal displays.

## 2. Signed Two's Complement Representation and Negation

Hardware arithmetic requires representing both negative and positive integers cleanly with a single adder circuit. Among sign-magnitude, one's complement, and two's complement, modern processors use $N$-bit two's complement because zero has a unique encoding ($00\dots0_2$) and addition/subtraction share one carry-propagate datapath. The most significant bit $b_{N-1}$ carries weight $-2^{N-1}$ rather than $+2^{N-1}$:

$$S(B) = -b_{N-1}\,2^{N-1} + \sum_{i=0}^{N-2} b_i\,2^i, \qquad S(B) \in [-2^{N-1},\; 2^{N-1} - 1].$$

Notice the fundamental asymmetry: $-2^{N-1}$ ($10\dots0_2$) has no positive counterpart $+2^{N-1}$ within $N$ bits. To negate any representable integer $X$ (other than $-2^{N-1}$), invert every bit and add $1$: $-X = \overline{X} + 1 \pmod{2^N}$, which follows directly from $X + \overline{X} = 2^N - 1 \equiv -1 \pmod{2^N}$. Sign extension widens an $N$-bit two's-complement number to $M > N$ bits by replicating $b_{N-1}$ into the upper $M - N$ bit positions, preserving numeric value identically because $-2^{M-1} + \sum_{i=N-1}^{M-2} 2^i = -2^{N-1}$.

## 3. Carry-Out, Overflow Detection, and Gray/Hamming Codes

An $N$-bit binary adder produces an $N$-bit sum $S_{N-1..0}$ and a carry-out $C_N$, which represent two completely distinct failure conditions depending on interpretation:
- **Unsigned overflow:** Occurs if and only if $C_N = 1$ (for addition) or borrow-out $C_N = 0$ (for subtraction $A + \overline{B} + 1$), signaling the true sum exceeds $2^N - 1$ or drops below $0$.
- **Signed two's-complement overflow ($V$):** Occurs when two operands of identical sign produce a result of the opposite sign, or equivalently when the carry into and carry out of the sign bit differ:
  $$V = C_N \oplus C_{N-1} = (A_{N-1} B_{N-1} \overline{S_{N-1}}) + (\overline{A_{N-1}}\,\overline{B_{N-1}} S_{N-1}).$$
  When adding a positive and negative signed number, overflow is mathematically impossible regardless of whether $C_N = 1$.

Beyond arithmetic, digital interfaces encode states using unit-distance codes. The Hamming distance $d_H(x, y)$ counts bit positions where two codewords differ. Standard binary-to-Gray conversion $G_{N-1} = B_{N-1}$, $G_i = B_{i+1} \oplus B_i$ ensures consecutive integers satisfy $d_H(G(k), G(k+1)) = 1$, preventing transient multi-bit skew glitches on asynchronous buses. Appending a single even-parity bit raises minimum codeword distance from $1$ to $2$, enabling single-bit error detection ($d_{\min} \ge 2$) without error correction (which requires $d_{\min} \ge 3$).

## 4. First-Principles Derivation

### A. Modular $2^N$ Ring Proof of Two's-Complement Arithmetic and Sign Extension

Consider the finite commutative ring $\mathbb{Z}/2^N\mathbb{Z}$ of integers modulo $2^N$. Define the canonical bijection $\phi: \{0,1\}^N \to [-2^{N-1},\; 2^{N-1} - 1]$ via $S(B) = -b_{N-1} 2^{N-1} + \sum_{i=0}^{N-2} b_i 2^i$. Comparing $S(B)$ with the unsigned integer $U(B) = b_{N-1} 2^{N-1} + \sum_{i=0}^{N-2} b_i 2^i$ gives the exact congruence relation:

$$S(B) = U(B) - b_{N-1}\,2^N \equiv U(B) \pmod{2^N}.$$

Because $S(B)$ and $U(B)$ occupy the exact same congruence class modulo $2^N$, adding two unsigned bit vectors modulo $2^N$ automatically computes the signed sum modulo $2^N$:

$$S(A) + S(B) \equiv U(A) + U(B) \equiv U(A +_N B) \equiv S(A +_N B) \pmod{2^N}.$$

Whenever the true mathematical sum $S(A) + S(B)$ lies inside $[-2^{N-1},\; 2^{N-1} - 1]$, uniqueness of representatives in $\mathbb{Z}/2^N\mathbb{Z}$ forces exact equality $S(A +_N B) = S(A) + S(B)$ with zero special-case sign circuitry. Additive inversion follows immediately: for any bit vector $x$, bitwise inversion satisfies $U(x) + U(\overline{x}) = \sum_{i=0}^{N-1} 2^i = 2^N - 1$, so

$$-x \equiv 2^N - x = (2^N - 1 - x) + 1 = \overline{x} + 1 \pmod{2^N}.$$

Setting $x = 0$ gives $\overline{0} + 1 = (2^N - 1) + 1 = 2^N \equiv 0 \pmod{2^N}$, proving zero has a unique representation (eliminating the $+0 / -0$ ambiguity of sign-magnitude and one's complement). Setting $x = -2^{N-1}$ ($10\dots0_2$) gives $\overline{10\dots0_2} + 1 = 01\dots1_2 + 1 = 10\dots0_2 = -2^{N-1}$, proving that negating the most negative integer overflows back onto itself. Finally, extending bit $b_{N-1}$ into positions $N, \dots, M-1$ multiplies $-2^{M-1} + \sum_{i=N-1}^{M-2} 2^i$ by $b_{N-1}$; evaluating the geometric sum $\sum_{i=N-1}^{M-2} 2^i = 2^{M-1} - 2^{N-1}$ yields $-2^{M-1} + (2^{M-1} - 2^{N-1}) = -2^{N-1}$, proving value invariance under arbitrary sign extension.

### B. Exact Signed Overflow Equivalence Proof ($V = c_{N-1} \oplus c_N$)

Decompose two $N$-bit two's-complement operands $A$ and $B$ into their sign bits $(a_{N-1}, b_{N-1})$ and unsigned $(N-1)$-bit lower magnitudes $(A_L, B_L) \in [0,\; 2^{N-1} - 1]$:

$$A = -a_{N-1}\,2^{N-1} + A_L, \qquad B = -b_{N-1}\,2^{N-1} + B_L.$$

Adding the lower $N - 1$ bits with initial carry-in $c_0 \in \{0, 1\}$ produces an $(N-1)$-bit lower sum $S_L \in [0,\; 2^{N-1} - 1]$ and carry $c_{N-1} \in \{0, 1\}$ into the sign stage:

$$A_L + B_L + c_0 = c_{N-1}\,2^{N-1} + S_L.$$

The MSB full adder then sums $a_{N-1}$, $b_{N-1}$, and $c_{N-1}$ to generate sign-bit sum $s_{N-1}$ and carry-out $c_N$:

$$a_{N-1} + b_{N-1} + c_{N-1} = 2\,c_N + s_{N-1} \implies -s_{N-1} = 2\,c_N - a_{N-1} - b_{N-1} - c_{N-1}.$$

Substitute both identities into the signed value $S = -s_{N-1} 2^{N-1} + S_L$ and subtract the true sum $A + B + c_0$:

$$\begin{aligned}
S &= (2\,c_N - a_{N-1} - b_{N-1} - c_{N-1})\,2^{N-1} + (A_L + B_L + c_0 - c_{N-1}\,2^{N-1}) \\
  &= (-a_{N-1}\,2^{N-1} + A_L) + (-b_{N-1}\,2^{N-1} + B_L) + c_0 + 2^N(c_N - c_{N-1}) \\
  &= (A + B + c_0) + 2^N\,(c_N - c_{N-1}).
\end{aligned}$$

Because $c_N, c_{N-1} \in \{0, 1\}$, the wraparound error $2^N(c_N - c_{N-1})$ vanishes if and only if $c_N = c_{N-1}$. Specifically, $c_{N-1} = 1, c_N = 0$ signals positive overflow ($S$ wrapped down by $-2^N$), while $c_{N-1} = 0, c_N = 1$ signals negative overflow ($S$ wrapped up by $+2^N$). Therefore, signed overflow is rigorously equivalent to the single XOR gate:

$$V = c_{N-1} \oplus c_N.$$

### C. Fixed-Point Dynamic Range, ULP Error, and Quantization SQNR

An $N$-bit signed Q$I.F$ fixed-point word ($1 + I + F = N$, including sign bit) scales a two's-complement integer by $2^{-F}$, defining the **Unit in the Last Place (ULP)** or quantization step $\Delta = 2^{-F}$ across span $[-2^{N-1}\Delta,\; (2^{N-1}-1)\Delta]$. Truncating lower bits introduces a negative bias $e_{\text{trunc}} \in [-\Delta, 0]$ (mean $-\Delta/2$), whereas unbiased round-to-nearest bounds error symmetrically to $e_q \in [-\Delta/2,\; +\Delta/2]$. Modeling $e_q$ as uniformly distributed over $[-\Delta/2, +\Delta/2]$ gives quantization noise variance:

$$\sigma_q^2 = \frac{1}{\Delta} \int_{-\Delta/2}^{+\Delta/2} e^2\,de = \frac{\Delta^2}{12} = \frac{2^{-2F}}{12}.$$

For a full-scale sinusoidal input $x(t) = A_{\text{fs}}\sin(\omega t)$ with peak amplitude $A_{\text{fs}} = 2^{N-1}\Delta$, average signal power is $P_{\text{sig}} = A_{\text{fs}}^2 / 2 = 2^{2N-3}\Delta^2$. Taking the ratio yields the classical Signal-to-Quantization-Noise Ratio (SQNR) and peak-to-ULP dynamic range:

$$\text{SQNR}_{\text{dB}} = 10\log_{10}\!\left(\frac{2^{2N-3}\Delta^2}{\Delta^2 / 12}\right) = 10\log_{10}\!\left(\frac{3}{2}\,2^{2N}\right) = 20 N \log_{10}(2) + 10\log_{10}(1.5) \approx 6.02\,N + 1.76\text{ dB}.$$

Every additional bit of fixed-point register width expands dynamic range by $20\log_{10}(2) \approx 6.02\text{ dB}$ and halves the worst-case ULP rounding error $\Delta / 2 = 2^{-(F+1)}$.

## 5. Quantitative Scaling & Regime Comparison

| Representation / Code ($N$ bits) | Representable Range / States | Zero Encodings | Add/Sub Hardware Overhead | Error / Overflow Criterion | Primary Engineering Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Unsigned binary | $[0,\; 2^N - 1]$ | $1$ (`0...0`) | Single $N$-bit ripple/CLA adder | Unsigned carry $C_N = 1$ (add) or $0$ (sub) | Maximum nonnegative range; cannot encode signed quantities |
| Sign-magnitude | $[-(2^{N-1}-1),\; 2^{N-1}-1]$ | $2$ (`+0`, `-0`) | Separate magnitude comparator + adder/subtractor | Magnitude carry $C_{N-1} = 1$ | Simple sign flip; awkward ALU and dual-zero comparisons |
| One's complement | $[-(2^{N-1}-1),\; 2^{N-1}-1]$ | $2$ (`0...0`, `1...1`) | Adder + end-around carry loop ($+C_N$) | $C_N \oplus C_{N-1}$ with end-around carry | Symmetric range; extra carry cycle and redundant zero |
| Two's complement | $[-2^{N-1},\; 2^{N-1}-1]$ | $1$ (`0...0`) | Single adder with $B \oplus \text{SUB}$, $c_0 = \text{SUB}$ | $V = c_{N-1} \oplus c_N$ | Universal ALU standard; asymmetric $-2^{N-1}$ cannot negate |
| Signed Q$I.F$ fixed-point | $[-2^{I},\; 2^{I} - 2^{-F}]$ | $1$ (`0...0`) | Identical integer ALU; shifts on multiply | Same $V$ plus $\pm 2^{-(F+1)}$ ULP rounding | Deterministic latency; fixed dynamic range ($6.02 N\text{ dB}$) |
| Packed BCD ($4k$ bits) | $[0,\; 10^k - 1]$ | $1$ per digit | Binary adder + `+6` correction per nibble | Decimal digit carry $> 9$ | Exact base-$10$ decimals; wastes $(16^k - 10^k)/16^k$ codes |
| Binary-reflected Gray | $2^N$ cyclic states | $1$ (`0...0`) | $G = B \oplus (B \gg 1)$; XOR-tree inverse | Single-bit step $d_H = 1$ across boundaries | Glitch-free async FIFO pointers; unsuitable for direct addition |

## 6. Worked Example: 8-Bit Two's Complement Arithmetic and Overflow Audit

Evaluate $A = -74_{10}$ and $B = -68_{10}$ in $8$-bit two's complement ($[-128, +127]$):
1. **Encode operands:** $+74_{10} = 0100\,1010_2$, so inverting and adding $1$ yields $A = 1011\,0110_2$ ($\text{0xB6}$). Similarly, $+68_{10} = 0100\,0100_2 \implies B = 1011\,1100_2$ ($\text{0xBC}$).
2. **8-bit binary addition:**
   $$\begin{aligned}
   1011\,0110_2 + 1011\,1100_2 &= (1)\;0111\,0010_2 \quad (\text{0x72} = +114_{10}),
   \end{aligned}$$
   where carry into the sign bit is $C_7 = 0$ (sum of lower 7 bits $54 + 60 = 114 < 128$) and carry out of the sign bit is $C_8 = 1$.
3. **Overflow verdict:** Signed overflow is $V = C_8 \oplus C_7 = 1 \oplus 0 = 1$, confirming the true sum $-142_{10} < -128_{10}$ wrapped modulo $256$ to $+114_{10}$. Unsigned interpretation of the same bit addition gives $182 + 188 = 370 = 256 + 114$ ($C_8 = 1$ unsigned carry).
4. **Gray check:** The 4-bit integer $6_{10} = 0110_2$ maps to Gray code $G_3 = 0$, $G_2 = 0 \oplus 1 = 1$, $G_1 = 1 \oplus 1 = 0$, $G_0 = 1 \oplus 0 = 1$, giving $0101_2$; $7_{10} = 0111_2$ maps to $0100_2$, differing in exactly one bit.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Asymmetric Negation Trap (`abs(-2^{N-1})`):** Because $+2^{N-1}$ does not exist in $N$-bit two's complement, computing `-x` or `abs(x)` on `0x80` ($-128$ in 8-bit) silently returns `-128` while setting $V = 1$. Unchecked DSP filters or control loops wrap sign polarity completely unless explicit saturating logic clamps $-(-2^{N-1}) \to 2^{N-1} - 1$.
2. **Silent Sign-Extension Width Mismatch in RTL/HDLs:** Mixing signed and unsigned operands in Verilog/SystemVerilog causes the entire expression to revert to unsigned zero-extension, turning negative offsets like `4'sb1110` ($-2$) into `+14` when widened to 8 bits unless every operand is explicitly declared `signed`.
3. **Truncation DC Bias vs. Rounding Limit Cycles:** In recursive fixed-point digital filters, simple right-shift truncation (`>>> F`) always rounds toward $-\infty$ (introducing a persistent $-\Delta/2$ DC offset that accumulates in integrators), whereas symmetric round-to-nearest-even prevents bias drift at the cost of an extra half-ULP addition and carry chain.
4. **Asynchronous Multi-Bit Bus Skew Beyond Gray Boundaries:** While Gray coding guarantees $d_H = 1$ between adjacent integers $k$ and $k + 1$, a counter that increments by $+2$ or jumps non-sequentially flips multiple Gray bits simultaneously—destroying unit-distance protection across clock boundaries unless step size is strictly constrained to $\pm 1$.

Fixed-width two's-complement arithmetic assumes modular wraparound unless explicit saturating clamping logic is added. Hardware floating-point formats (IEEE-754), algebraic ECC codecs, foundry PDK sign-off, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are explicitly outside this synthetic module.
