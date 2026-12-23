[mirl](../README.md) / [opt](README.md) / **reuse**

# mirl.opt.reuse

reuse across trips: a call a loop's trip makes that an earlier trip already made, with the same arguments, reads
the earlier trip's result instead of calling again

a loop is taken where it holds no loop, has one latch, and writes no memory: each instruction of it is a call that
reaches no memory beyond its callee's frame (`mirl.opt.instance.pure_call`) or one whose row writes nothing, orders
nothing and is neither volatile nor kept. a call `b` of the loop is given the result of call `a` of the trip before
where `a` stands in a block that dominates the latch, so every trip that goes round made it, and `b` on trip t + 1
computes what `a` computed on trip t: their trees match operand by operand, by opcode, flags, secrecy, result types
and immediates, down to values from outside the loop, equal ones or equal constants, and to sums of one stepping
parameter of the loop (`mirl.pass.analysis.induction`) and a constant, where `a`'s constant is `b`'s plus the step.
each instruction of a tree is one that may merge with an equal one, a load, which reads what no write of the loop
changes, or such a call, so the trees compute the same values, and `a` returned on trip t, so `b` would have
returned the same results on trip t + 1.

the first trip has no trip before it, so the loop's first trip is peeled: a copy of the loop's blocks runs it, every
edge that entered the loop enters the copy, the copy's latch enters the loop, and the copy's exits leave as the
loop's do. the loop's header takes a parameter for each `b`, passed `a`'s copy from the copy's latch and `a` from
the loop's own, and every reader of `b` in the loop reads it. `b` goes. a chain, as `b` matched by `c` of the trip
after, passes the parameter that stands for `b`.

a loop is peeled only where its blocks hold at most SIZE instructions and some call of it is reused, so the copy
buys a call per trip. a loop that requires constant time is not taken, as a peeled trip changes the branches it
makes. the pass adds no branch that depends on a value other than the loop's own.

Source: [`src/opt/reuse.mach`](../../../src/opt/reuse.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pair`](#pair) | `rec` | a call of a loop and the call of the trip before whose results it reads |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `REUSE` | `Pass` | `Pass{...}` | the pass, over the loops of each function |

## Types

### Pair

```mach
pub rec Pair {
    a: Instruction;
    b: Instruction;
}
```

a call of a loop and the call of the trip before whose results it reads

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `Instruction` | the call that stands in a block dominating the latch |
| `b` | `Instruction` | the call that reads its results |

