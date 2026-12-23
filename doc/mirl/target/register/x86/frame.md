[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **frame**

# mirl.target.register.x86.frame

the x86-64 frame code: the instructions of each move the frame makes

an offset is a 32-bit displacement of the address it is added at, so an add
is a lea, which sets no flag, and a load or store addresses its slot as
base plus displacement. an offset past 32 bits is refused `reach`, as no
frame reaches that far. a load or store is the row of the width the frame
code's binding chose for the register and the slot's size, from the widths
below: the general moves at each size, the xmm moves of a binary16, a
binary32, a binary64 and a whole register, sse's on a build without avx and
avx's on one with it, avx's moves of a vector of 4, 8, 16 or 32 bytes in a
ymm register, and the same in a zmm register with avx-512f's vmovdqu64 of 64
bytes, its opmask left out, all unaligned, so no slot needs more than its own
alignment. a vex row's evex twin reaches xmm16 to xmm31 and ymm16 to ymm31
where the build holds it (`mirl.machine.wider`), and an sse row has no such
twin. avx-512f without avx-512vl has no twin of 16 or 32 bytes, so those
store by vextracti32x4 and vextracti64x4 of the zmm register's lowest part
and load by vbroadcasti32x4 and vbroadcasti64x4. avx's move of 16 or 32
bytes is vmovdqu and not vmovups, as intel lists the one as data operand
independent and not the other (768547, table 1), so a constant-time function
may spill a secret. sse2 and avx have no 16-bit store of an xmm register, so
a binary16 stores through a general scratch, and loads by pinsrw or vpinsrw,
which take none. that width is the one move here that takes a scratch, so it
alone states one.

a save the frame pushes is a push and pop of the whole general register,
and the stack pointer is released before the pops by `add rsp, n`, the
release windows x64's unwinder takes for an epilogue's when no frame
pointer is set (x64 prolog and epilog, "epilog code"), which a lea from
the stack pointer is not.

windows x64 moves the stack pointer down past a page through __mirl_chkstk,
which takes the bytes in eax, touches each page and leaves rsp as it was,
so the move is `mov eax, n; call __mirl_chkstk; sub rsp, n`, the bytes
subtracted as an immediate so the stack pointer stays a known offset from its
entry value for the constant-time walk. x86 has no offset
that scales: a selection's vector registers have one width.

Source: [`src/target/register/x86/frame.mach`](../../../../../src/target/register/x86/frame.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FRAME` | `Code` | `Code{...}` | the x86-64 frame code |

