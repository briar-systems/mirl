[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **move**

# mirl.target.register.x86.move

the x86-64 moves: the value of one register into another of its class, and
the exchange of two

a general register moves at each of its views, the 64-bit one for a whole
value and the narrower ones where a copy places a part, the high bytes ah to
bh moving to and from the low ones of the legacy four, which no rex prefix
names. an xmm register moves whole by movaps, or under avx by vmovdqa, as
avx's ymm does, whose evex twin reaches xmm16 to xmm31 and ymm16 to ymm31
where avx-512vl is held. avx-512f's zmm moves by vmovdqa64 with its opmask
left out, and where avx-512f is held without avx-512vl so do an xmm and a
ymm register, within the zmm of their number. the catalog marks the timing
of both independent of their data under doit where it marks vmovaps
dependent, so a constant-time function's holding of integer vectors on an
avx build is not timed by the move a copy lowers to. xchg
exchanges two general registers at each view in one instruction, the swap
that breaks a copy cycle with no scratch register free. sse has no
exchange, so a cycle of xmm registers goes through a scratch or the stack.
an opmask register moves whole by avx-512bw's kmovq, the extension its
values are held under (`mirl.target.register.x86.rules`).

Source: [`src/target/register/x86/move.mach`](../../../../../src/target/register/x86/move.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOVES` | `Table` | `Table{...}` | the x86-64 moves |

