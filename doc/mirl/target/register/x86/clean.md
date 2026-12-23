[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **clean**

# mirl.target.register.x86.clean

the x86-64 cleaning: the upper halves of the vector registers, which vzeroupper clears

an instruction naming a ymm or zmm register leaves the bits of the vector
registers above their xmm registers in a state the processor tracks as
dirty, and while it is dirty every sse instruction of legacy encoding either
waits on a transition or merges the upper bits it does not write, on every
trip of a loop. sysv and win64 both want the state clean at every call and
return, so the cleaning stage writes vzeroupper before each where it may be
dirty, ahead of the epilogue where the frame has one, and before an sse
instruction of legacy encoding that no encoding writes in vex
(`vex.ENCODINGS`), as sha's. vzeroupper requires avx, so a build without it,
which names no ymm register, writes none.

Source: [`src/target/register/x86/clean.mach`](../../../../../src/target/register/x86/clean.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CLEANING` | `Cleaning` | `Cleaning{...}` | the x86-64 cleaning |

