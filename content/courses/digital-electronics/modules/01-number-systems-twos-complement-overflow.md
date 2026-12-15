# Positional Number Systems, Two's Complement Arithmetic, and Overflow Bounds

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 4. Worked Example: 8-Bit Two's Complement Arithmetic and Overflow Audit

Evaluate $A = -74_{10}$ and $B = -68_{10}$ in $8$-bit two's complement ($[-128, +127]$):
1. **Encode operands:** $+74_{10} = 0100\,1010_2$, so inverting and adding $1$ yields $A = 1011\,0110_2$ ($\text{0xB6}$). Similarly, $+68_{10} = 0100\,0100_2 \implies B = 1011\,1100_2$ ($\text{0xBC}$).
2. **8-bit binary addition:**
   $$\begin{aligned}
   1011\,0110_2 + 1011\,1100_2 &= (1)\;0111\,0010_2 \quad (\text{0x72} = +114_{10}),
   \end{aligned}$$
   where carry into the sign bit is $C_7 = 0$ (sum of lower 7 bits $54 + 60 = 114 < 128$) and carry out of the sign bit is $C_8 = 1$.
3. **Overflow verdict:** Signed overflow is $V = C_8 \oplus C_7 = 1 \oplus 0 = 1$, confirming the true sum $-142_{10} < -128_{10}$ wrapped modulo $256$ to $+114_{10}$. Unsigned interpretation of the same bit addition gives $182 + 188 = 370 = 256 + 114$ ($C_8 = 1$ unsigned carry).
4. **Gray check:** The 4-bit integer $6_{10} = 0110_2$ maps to Gray code $G_3 = 0$, $G_2 = 0 \oplus 1 = 1$, $G_1 = 1 \oplus 1 = 0$, $G_0 = 1 \oplus 0 = 1$, giving $0101_2$; $7_{10} = 0111_2$ maps to $0100_2$, differing in exactly one bit.

## 5. Model Assumptions and Scope Boundaries

Fixed-width two's-complement arithmetic assumes modular wraparound unless explicit saturating clamping logic is added. Hardware floating-point formats (IEEE-754) and algebraic ECC codecs are deferred outside this module. All examples are synthetic instructional models.
