[mirl](../README.md) / [legal](README.md) / **rotate**

# mirl.legal.rotate

rotates the target does not run natively, made two shifts and an or

a target states the widths its rotates run at and what must hold for them (`mirl.target.capability.Rotate`), as
x86-64's rol and ror at every width, aarch64's ror at 32 and 64 bits and risc-v's at 32 and 64 under zbb or zbkb, and
a vector's where a unit the function's code meets packs it (`mirl.transform.rotate.runs`), as avx-512's vprold. a
rotate at any other width, or on a build that does not meet the condition, is rewritten: the operand is
shifted one way by the count masked to the width less one and the other way by the negated count masked alike, the
two or'd together, a constant count's masks folded here. the widths are powers of two, so the masks take the counts
modulo the width, both are below it, and a count of zero shifts the operand by zero both ways and gives it back.
the shifts then go to the narrow and wide legalisations and the shift bounding as any other, so the pass runs ahead
of them.

the rewrite is a negation, two ands, two shifts and an or, with no branch and no memory access, so it keeps constant
time, and every instruction it makes reads as the rotate it replaces, which carries the secrecy over.

Source: [`src/legal/rotate.mach`](../../../src/legal/rotate.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ROTATES` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the rotates it rewrites and never touches an edge or a block |

