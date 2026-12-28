[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **bound**

# mirl.target.register.x86.bound

the minimums and maximums of the x86-64 table: fmin, fmax, fminnum and fmaxnum
of binary32 and binary64, each an sse sequence with no branch

minss and maxss, and their sd forms, give the second operand where the two
compare equal or either is a nan, so alone they are none of the ir's four.
each sequence starts from m, minss or maxss of a then b, which is the right
result wherever the operands are numbers that differ, and corrects the rest
with compare masks:

- two equal numbers differ only as zeros of two signs, where m is b. fmin and
  fminnum or into m the bits of a under the mask of equality, so either zero
  negative gives negative zero, and fmax and fmaxnum and m with a or the mask
  of inequality, so either zero positive gives positive zero.
- fmin and fmax or the mask of an unordered pair into the result, all ones,
  which is a nan, where either operand is one.
- minss and maxss give b where a is a nan, which fminnum and fmaxnum want. where
  b is a nan they want a, so they and the result with the mask of b ordered
  with itself and or in a under its complement. where both are nans that is
  a, a nan.

the masks are cmpss and cmpsd under the predicates eq (0), unord (3), neq (4)
and ord (7), every one of sse2's eight, so no extension is needed. the
result is tied to a at the minimum or maximum, after the last read of a.
the rules are in the table's list. the packed forms are the same sequences of
cmpps, minps and maxps, and their pd forms, lane by lane in one register. in a
ymm register (`E_W`) they are the vex rows, whose three operands need no copy
of a. in a zmm register (`E_Z`) the compares write k registers, and what they
correct is one instruction merged under each mask: a or'ed or and'ed into the
lanes that compare equal, and a + b, a nan, or a itself where a lane is a nan.

Source: [`src/target/register/x86/bound.mach`](../../../../../src/target/register/x86/bound.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `N_FMIN` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMAX` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMINNUM` | `[1]Node` | `[1]Node{...}` |  |
| `N_FMAXNUM` | `[1]Node` | `[1]Node{...}` |  |
| `E_FMIN_FS` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_FMIN_FD` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_FMAX_FS` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_FMAX_FD` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_FMINNUM_FS` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_FMINNUM_FD` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_FMAXNUM_FS` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_FMAXNUM_FD` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_VECTOR_FMIN_FS` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VECTOR_FMIN_FD` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VECTOR_FMAX_FS` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VECTOR_FMAX_FD` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_VECTOR_FMINNUM_FS` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_VECTOR_FMINNUM_FD` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_VECTOR_FMAXNUM_FS` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_VECTOR_FMAXNUM_FD` | `[11]Emit` | `[11]Emit{...}` |  |
| `E_WFMIN_FS` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_WFMIN_FD` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_WFMAX_FS` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_WFMAX_FD` | `[6]Emit` | `[6]Emit{...}` |  |
| `E_WFMINNUM_FS` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_WFMINNUM_FD` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_WFMAXNUM_FS` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_WFMAXNUM_FD` | `[8]Emit` | `[8]Emit{...}` |  |
| `E_ZFMIN_FS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMIN_FD` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMAX_FS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMAX_FD` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMINNUM_FS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMINNUM_FD` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMAXNUM_FS` | `[5]Emit` | `[5]Emit{...}` |  |
| `E_ZFMAXNUM_FD` | `[5]Emit` | `[5]Emit{...}` |  |

