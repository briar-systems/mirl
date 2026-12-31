[mirl](../README.md) / [opt](README.md) / **idle**

# mirl.opt.idle

idle loop removal: a loop that ends, has no effect and computes nothing read after it is entered no more, each edge
into it going on to the block it leaves to (doc/analysis/idle.md)

a loop is idle where three things hold:

- it ends. it is counted (`mirl.pass.analysis.induction`), its stepping parameter reaches a value its test leaves at
  (`ends`), and no path of one trip goes round inside it, so each trip comes to the test.
- each instruction of it is one dead code removal takes where nothing reads it (`mirl.opt.dce.removable`): it writes
  nothing, may trap on no path but for the fault of a plain load, is not volatile and calls nothing that may write,
  trap or not return. its branches are plain ones.
- nothing outside it reads a value it defines, and every edge out of it enters one block with the same arguments, so
  what runs after it is the same whichever trip left it and by whichever edge.

the edges into the loop then enter a block that jumps to the block after it, passing what the loop passed, and the
loop's blocks go. a variable the loop bound is unavailable from there on, since no value holds what the loop left in it
and the one from before the loop is stale.

a loop around an idle one may be idle once that one is gone, so the pass goes over the function again until it
removes none, one level of nesting each time.

it costs each counted loop its instructions up to the first that stays, and the uses of its values. it removes
branches and the time their loop took, so it breaks constant time and every function that requires it is skipped.

Source: [`src/opt/idle.mach`](../../../src/opt/idle.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `IDLE` | `Pass` | `Pass{...}` | the pass: it removes blocks and edges |

