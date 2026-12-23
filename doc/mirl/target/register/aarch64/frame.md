[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **frame**

# mirl.target.register.aarch64.frame

the aarch64 frame code: the instructions of each move the frame makes

an offset of twelve unsigned bits, or of twelve shifted up by twelve, is an
add's or a sub's immediate, and one of both halves is two of them. a larger
one is built with movz and movk in the scratch register, or in the
destination when it is neither the source nor the stack pointer, and added
by the extended register form, which takes the stack pointer at either
end. an offset that scales with the vector length is added by addvl, in
bytes of a z register, or addpl, in bytes of a p register, which step by
the vector length themselves.

two saves of one width at adjacent slots move by stp and ldp, the frame
record's first, as darwin's compact unwind reads it.

windows arm64 moves the stack pointer down past a page through __mirl_chkstk,
which takes the bytes over 16 in x15, touches each page and leaves sp and
x15 as they were, overwriting x16, x17 and the flags alone (microsoft's
"arm64 exception handling" and "overview of arm64 abi conventions"), so the
move is `mov x15, #n/16; bl __mirl_chkstk; sub sp, sp, x15, uxtx #4`, the
extended form `lsl #4` names where sp is an operand.

a load or store is the row of the width the frame code's binding chose for
the register and the slot's size: the base loads and stores of x at each
size, of xzr at each size, which stores zero bytes from no register held,
of v at each scalar size and whole, and sve's whole z and p register
forms, whose offset counts registers of the vector length. a register is
named through the view of its class the row's position takes first among
those it is or holds, a word or byte of an x register, wzr of xzr, an s or
d of a v register, as masc's file places it. an offset
the row's unsigned immediate cannot hold is added into the scratch first.

Source: [`src/target/register/aarch64/frame.mach`](../../../../../src/target/register/aarch64/frame.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FRAME` | `Code` | `Code{...}` | the aarch64 frame code |

