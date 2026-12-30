[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **order**

# mirl.machine.layout.order

the order blocks are laid out in

a greedy topological order over the forward edges. each block is followed by
its likely successor when that one is ready, the successor deepest in loops
so a loop's own successor wins over the way out of it, then the last one
listed, and otherwise by the ready block earliest in reverse postorder.
blocks the entry does not reach are dropped, and cold blocks go last
(`mirl.machine.cold`): those that end in a fault or call a function declared
cold, and those every path from or to which is cold, in the order they become
ready. no hot block is followed by a cold one it could fall into. the graph is
the function's with every bypassed block's name replaced by the block it
lands at.

before fitting the loops, a short single latch can stand just before its
header. the latch falls into the header, the test falls into the exit and
a matching entry can fall into the latch. charge a lost entry fallthrough
against the latch jumps saved at the loop's estimated frequency. debug
descriptions do not decide a match. shared copies keep only what both
paths state, ending a binding either path changes without agreement.

where the target states a line, each hot innermost loop is kept within as few
lines as its length allows: a loop with no loop inside it, whose header is
not cold, and whose blocks that are not cold lie in one run of the order. the
run's first block is aligned to the line with a span to the run's last, so
the alignment pads only where the run would otherwise reach into one more
line, as the assembler measures it once its branches are settled. the header
block of every other loop whose header is not cold, which runs once a trip
however the rest of the loop is laid, is kept within its least lines the same
way. a fetch from one line per trip is what such a block costs the front end
on the measured x86 hosts (mirl#1364). a header the dispatch rule aligns keeps
that alignment.

Source: [`src/machine/layout/order.mach`](../../../../src/machine/layout/order.mach)

Uses types from [`mirl.machine.layout.exit`](exit.md).

| Functions | |
| :--- | :--- |
| [`order`](#order) | the blocks of a function in the order they are laid out |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FIT` | `Pass` | `Pass{...}` | the record of keeping hot innermost loops within their least lines, by which a build turns it on or off |

## Functions

### order

```mach
pub fun order(a: *std.allocator.Allocator, m: *Module, x: *Framed, t: *Threads, target: *Isa, ctx: *masc.core.state.Context, line: u32, boundaries: *std.collections.vector.Vector[u32], spans: *std.collections.vector.Vector[u32]) res[std.collections.vector.Vector[u32], mirl.machine.layout.exit.Error]
```

the blocks of a function in the order they are laid out

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `m` | the module, whose declarations state which functions are cold |
| `x` | the framed function, whose matching entry and latch copies may be shared on success |
| `t` | where its bypassed blocks land |
| `target` | the layout rules to optimise under, nil when not optimising |
| `ctx` | the context that admits the function's branch forms |
| `line` | the line a hot innermost loop is kept within as few of as its length allows, 0 for none |
| `boundaries` | alignment by block, empty if no block needs padding |
| `spans` | by block, the block that ends the span its alignment keeps within its least lines, NONE for none, empty if no block states a span |
| **returns** | every block that stays, the entry first, or why it was refused |

