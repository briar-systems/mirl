[mirl](../README.md) / [opt](README.md) / **contract**

# mirl.opt.contract

float contraction: a float add or subtract of a product becomes one fused
multiply-add where the visited function permits float contraction

`fadd(fmul(a, b), c)` and `fadd(c, fmul(a, b))` become `fma(a, b, c)`,
`fsub(fmul(a, b), c)` becomes `fma(a, b, fneg(c))` and `fsub(c, fmul(a, b))`
becomes `fma(fneg(a), b, c)`. the fused operation rounds once where the pair
rounded twice, and a nan it gives is the one the target's fused rule
propagates, with its sign flipped where it is the negated operand of a
subtraction form, which is exactly the liberty
mirl.ir.relaxation.FLOAT_CONTRACT grants. the pass rewrites only a
function whose set holds the member, the build's joined with its own
(`mirl.ir.function.relaxations`).

it contracts only where the product feeds the add directly: the add or
subtract reads the result of a `fmul` that nothing else reads, so the multiply
is computed once and never twice. where both operands of the add are such
products, the first is the one fused. it contracts only where the visited
function computes the fused multiply-add natively: a scalar whose format the
selection holds with a native `fma` under its condition
(`mirl.target.capability.native`), or a vector a unit of the target packs
`fma` for, directly, over all its lanes (`mirl.target.vector.direct`). so it
never makes a call of the soft fused multiply-add, and a vector loop the
vectoriser formed, which runs before it, is never taken apart again. it never
contracts a value marked secret, an instruction marked secret or volatile, or
an operand a volatile access gives, in any function.

the rewrite keeps the type and the secrecy of what it rewrites, adds no
branch and no memory access, so it keeps constant time. the product it
leaves unread is dead code removal's.

Source: [`src/opt/contract.mach`](../../../src/opt/contract.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CONTRACT` | `Pass` | `Pass{...}` | the pass: it puts instructions in the slot of an add and never touches an edge or a block |

