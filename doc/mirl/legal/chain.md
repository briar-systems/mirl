[mirl](../README.md) / [legal](README.md) / **chain**

# mirl.legal.chain

multi-way branches as compare chains or indexed tables: a branch on a
selector's cases becomes a test of each run of cases in turn, or a branch on the
selector's distance from its least case where the target's tables admit it

a row whose rules state a case list over a selector branches to the target
after the first whose case the selector's value is, or to the first when
none is. the chain tests the cases in their order, each with `eq` and a
`cbr` to the case's target or on to the next test, a new block that takes
no parameters, and the last test goes on to the first target. a run of cases
next in the list, each one more than the one before it without passing the
selector's width, whose edges enter one target with the same arguments is one
test: the selector less the run's least case, unsigned, at most its length less
one, as `x == 1 || x == 2 || x == 3` is `(x - 1) <=u 2`. a branch with
no case is a `br` to the first target.

three runs or more whose edges enter one target with the same arguments, and
whose cases span fewer values than the register has bits, are one test too:
the range they span, and then, in a block of its own, the bit of a constant
mask the selector's distance into the range gives, as `c == 9 || c == 32 ||
c == 44` is `c <=u 44` and `(mask >> c) & 1`. the base is zero where every
such case is below the register's width. a switch whose cases are one such
set is tested so even where a table admits it. every target keeps the arguments
its edge passed, which the block the branch ended dominates, so every new
block reads them as they stand.

a branch the target's density admits, on a target whose address model can
place its table, stays a multi-way branch, indexed: its selector is the
distance from the least case, read unsigned at the width of the target's
register, and its cases are every value from 0 to its span,
each to the target of the case it stands for or to the first target where
no case does. a selector wider than the register is tested against the
count of entries, one past the span, at its own width first, and one
outside it is that count, which is no case, so the indexed branch never
reads a selector it truncated wrong. a branch already indexed is left as it
is. the selection branches through a table of the indexed branch's targets
after its first, testing the selector against their count.

a function that requires constant time never keeps an indexed branch: its
branch is always the compare chain, since a table jump is an address made
from the selector (section 5 rule 2 of the optimiser's design), and an
indexed branch already there is taken apart into the chain the same way.

on a structured target the pass takes only the branch with no case, and
leaves any other whole for the target's structured multi-way form, as SPIR-V's
`OpSwitch` and WebAssembly's `br_table` are. the chain branches on the
value the branch already branched on, and on no other, so it keeps
constant time as the branch did.

Source: [`src/legal/chain.mach`](../../../src/legal/chain.mach)

| Functions | |
| :--- | :--- |
| [`admitted`](#admitted) | whether the target's tables admit a branch on `cases`, a list in increasing order, whose entries from the least case to the greatest fit the register |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CHAIN` | `Pass` | `Pass{...}` | the pass: it adds blocks and edges, on every target, as each takes a branch with no case as a `br` |

## Functions

### admitted

```mach
pub fun admitted(t: *Target, cases: Slice[u64]) bool
```

whether the target's tables admit a branch on `cases`, a list in increasing
order, whose entries from the least case to the greatest fit the register.
a table is placed by the target's address model, so a target that carries
none branches through a chain

