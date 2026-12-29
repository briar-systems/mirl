[mirl](../README.md) / [opt](README.md) / **reduce**

# mirl.opt.reduce

reduction of a division or remainder by a constant to multiplies and shifts, and of an unsigned one by a value proved
a power of two to a shift or a mask

a quotient by a power of two is a shift, a signed one first adding the divisor less one to a negative dividend so it
truncates toward zero. a quotient by any other constant is the high half of a product by a magic number, shifted:
for an unsigned width N, the least shift s for which m = ceil(2^(N+s) / d) holds in N bits and m*d - 2^(N+s) is at
most 2^s, and where none does, m of N+1 bits at s = ceil(log2 d), its top bit added back as half the difference
between the dividend and the high half. a signed quotient takes the least s for which m = ceil(2^(N+s) / |d|) holds
in N bits and m*|d| - 2^(N+s) lies in (0, 2^(s+1)], which s = ceil(log2 |d|) - 1 always meets, reads m as signed and
adds the dividend back where its top bit is set, adds one for a negative dividend, and is negated for a negative
divisor. a remainder is the dividend less the quotient times the divisor.

each magic number is checked in closed form as it is made: m*d - 2^(N+s) lies in [0, 2^s] for an unsigned one,
whose dividends are below 2^N, and in (0, 2^(s+1)] for a signed one, whose dividends are at most 2^(N-1) in
magnitude, which is what makes the product exact for every dividend of the width, and a divisor whose magic fails
the check keeps its division.

a division is reduced only where the target states the high half it needs: a form of it at the width, or a multiply
at a width the narrow integer legalisation widens the high half to (`mirl.transform.narrow.runs_at`), the multiply's
condition met as the helper legalisation reads it (`mirl.transform.helper.multiplies`). a divisor of zero, one, minus
one or the least signed number, a vector, a width above the word the folder reads, and a division marked kept or
volatile, or in a function that requires constant time marked secret or of a secret dividend, keep their division.

an unsigned quotient or remainder by a value the power analysis (`mirl.pass.analysis.power`) proves a power of two
where the division reads it, as a dominating test of the divisor proves it, is the dividend shifted right by the
divisor's trailing zeros, a count the range analysis holds below the width, or masked by the divisor less one. the
divisor is not zero there, so no division that traps is taken away. a secret divisor keeps its division, and so does
a quotient by one the walk of a constant-time function's code takes as secret (`mirl.ct.oblivious.told`), as a count
of trailing zeros may take a time that depends on it.

it adds no branch, no memory access and no edge, so it keeps constant time.

Source: [`src/opt/reduce.mach`](../../../src/opt/reduce.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `REDUCE` | `Pass` | `Pass{...}` | the pass: it rewrites instructions in place within their blocks, never an edge |

