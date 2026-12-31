# Idle loops

`mirl.opt.idle` (`IDLE`) removes a loop that ends, has no effect and computes nothing read after it, as the loop that filled a local is once dead store elimination has taken its stores. It runs once, past every row that may empty a loop (dead store elimination, carrying, unswitching, unroll and jam) and ahead of the rows that copy one, so no pass unrolls or packs a loop that only counts. Dead code removal follows over the functions it changed and takes what only the loop read.

## When a loop is idle

- **It ends.** See below.
- **It has no effect.** Each instruction is one dead code removal takes where nothing reads it (`mirl.opt.dce.removable`): it writes nothing, may trap on no path but for the fault of a plain load, is not volatile, and calls nothing that may write, trap or not return. A plain load goes with its loop, whatever its address ([ir.md](../ir.md) 6.1). A volatile or atomic load keeps its loop, and so does a kept store, a fence, an inline assembly block and a slot marker.
- **Nothing reads it.** No instruction outside the loop uses a value it defines, and every edge out of it enters one block with the same arguments, none of them the loop's. A loop that leaves by a `brk` to the block its test leaves to is idle too, as what runs next is the same whichever edge left. One that leaves to two blocks, or passes one block different values, tells the code after it something, and stays.

A debug record is no use, so it keeps no loop. The variables the loop bound are unavailable after it, since the value from before the loop would be stale.

## That it ends

Only a counted loop (`mirl.pass.analysis.induction`) is asked. It has one latch and holds no other loop, and the pass checks that no edge of a trip goes back to a block of the same trip, so a cycle no block dominates keeps the loop. Each trip then comes to the header's test, with the stepping operand one step further.

Let the step be an odd multiple of `d`, a power of two. The numbers of `w` bits wrap, so over `2^w / d` trips the operand takes every number that differs from its start by a multiple of `d`. The loop ends exactly where the test leaves at one of those:

| test | it ends where |
|---|---|
| stays while the two are equal | always, as the next trip's number is another |
| stays while the two differ | `d` is 1, or the start and the bound are constants that agree modulo `d` |
| stays while strictly below or above the bound | `d` is 1, whatever the start and the bound, or the bound is a constant and the test leaves at the number `d - 1` short of an end of the order |
| stays at the bound too | the bound is a constant and the test leaves at such a number |

The last two rows hold since a test for order leaves at every number from some one on to an end of the order, and any `d` numbers next to each other hold one the operand takes. A loop that stays while `i <= n` for an `n` nothing is known of never ends where `n` is the greatest number, so it stays, and so does one that steps by two toward an unknown bound.

## Nests and constant time

A loop around an idle one is counted once the inner one is gone, so the pass goes over the function again until it removes none. It removes branches and the time their trips took, so it breaks constant time and skips every function that requires it.
