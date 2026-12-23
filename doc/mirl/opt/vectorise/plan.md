[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **plan**

# mirl.opt.vectorise.plan

legality and construction of vector steps

Source: [`src/opt/vectorise/plan.mach`](../../../../src/opt/vectorise/plan.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`plan`](#plan) | the steps of the vector loop at `c` lanes onto `into`, false where the function's code does not compute one of them packed: every operation of the latch in order, each splat of a value the loop does not define, each accumulator's reduction, and a vector of each stream's elements held in pieces |

---

## Functions

### plan

```mach
pub fun plan(x: *Run, n: u32, acc: *Accesses, accs: *std.collections.vector.Vector[Accumulator], c: u32, into: *Plan) res[bool, mirl.pass.refusal.Error]
```

the steps of the vector loop at `c` lanes onto `into`, false where the function's code does not compute one of them
packed: every operation of the latch in order, each splat of a value the loop does not define, each accumulator's
reduction, and a vector of each stream's elements held in pieces. where it is an operation of the latch that is not,
the plan names it (`Plan.refused`)

