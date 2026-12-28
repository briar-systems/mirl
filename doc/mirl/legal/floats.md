[mirl](../README.md) / [legal](README.md) / **floats**

# mirl.legal.floats

float forms: the float operations a held format computes no native form of,
built from the ones every held format has

a target states, for each number format it computes in, which of the
operations of `mirl.target.capability.OPTIONAL` it has and under what condition, such
as RISC-V's zfa. the pass reads those rows and the build's machine, never a
target's name, and stands in for an operation of a format whose row holds no
native form of it, when the operations its stand in reads are native. one it
has no stand in for is left, and selection refuses it by name. a vector is
taken lane by lane by the vector legalisation before the pass where no unit
computes it, and a packed one is left but for a sign operation.

every stand in below is exact under ieee 754-2019 for every operand, nans and
signed zeros included, given the rounding to nearest with ties to even the
ir's float arithmetic has, and a nan it gives is a nan of any sign and
payload, as the ir states for float arithmetic:

- fmin and fmax are fminnum and fmaxnum less a value that is positive zero
  where both operands are numbers and a nan where either is not, the square
  root of 0 or -1. both orders negative zero below positive zero and agree
  where both operands are numbers, and subtracting positive zero leaves every
  number as it is, negative zero and the infinities included, so the
  difference is fmin, or fmax, or a nan exactly when an operand is one.
- the integral roundings start from x rounded to an integer: with T the
  power of two at which the format's numbers are all integers, s is T with
  the sign of x where |x| \< T and a zero with the sign of x otherwise, made as
  the product of T and 0 or 1. where |x| \< T, x + s lies within T of s, a
  binade whose spacing is 1, so the sum rounds x to the nearest integer with
  ties to even, T being even, and taking s away again is exact. where |x| is
  T or more, an infinity or a nan, adding and taking away a zero of the sign
  of x gives x. call that t.
- fnearest is t with the sign of x. ffloor takes 1 from t where t > x, fceil
  adds 1 where t \< x, and fint is ffloor of |x| with the sign of x. each step
  of 1 is exact, since t is an integer of at most T. a zero result takes the
  sign of x, as the integral roundings give it, and a nonzero one already
  has it.
- select chooses between the bits of its operands as integers of the
  format's width, so no float register needs a select and the choice keeps
  every bit. one by a comparison of two floats of its own format is left on a
  target that makes the choice where the comparison left its answer
  (`mirl.target.capability.Held.masks`).
- fneg, fabs and fcopysign are integer code on the 32-bit words that hold the
  value, which changes the sign bit alone and needs no integer of the format's
  width. fcopysign is made so where the row has none, and all three where the row
  and the modes the build sets for it state that a subnormal an operation reads or
  gives may be zero (`mirl.target.capability.Held.flushes`), as the ir states that
  they keep every other bit. a vector is taken whole.

nothing made branches or reads memory, so the pass keeps constant time, and
every value made reads as the instruction it stands in for, its secrecy
included.

Source: [`src/legal/floats.mach`](../../../src/legal/floats.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FLOATS` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the one it stands in for and never touches an edge or a block |

