# Idle loops

`mirl.opt.idle` (`IDLE`) removes a loop that ends, has no effect and computes nothing read after it, as the loop that filled a local is once dead store elimination has taken its stores. It runs once, past every row that may empty a loop (dead store elimination, carrying, unswitching, unroll and jam) and ahead of the rows that copy one, so no pass unrolls or packs a loop that only counts. Dead code removal follows over the functions it changed and takes what only the loop read.

## When a loop is idle

- **It ends.** Some trip surely leaves it, whatever its start and its bound are ([ends](ends.md)). A loop that stays while `i <= n` for an `n` nothing is known of never ends where `n` is the greatest number, so it stays.
- **It has no effect.** Each instruction is one dead code removal takes where nothing reads it (`mirl.opt.dce.removable`): it writes nothing, may trap on no path but for the fault of a plain load, is not volatile, and calls nothing that may write, trap or not return. A plain load goes with its loop, whatever its address ([ir.md](../ir.md) 6.1). A volatile or atomic load keeps its loop, and so does a kept store, a fence, an inline assembly block and a slot marker.
- **Nothing reads it.** No instruction outside the loop uses a value it defines, and every edge out of it enters one block with the same arguments, none of them the loop's. A loop that leaves by a `brk` to the block its test leaves to is idle too, as what runs next is the same whichever edge left. One that leaves to two blocks, or passes one block different values, tells the code after it something, and stays.

A debug record is no use, so it keeps no loop. The variables the loop bound are unavailable after it, since the value from before the loop would be stale.

## Nests and constant time

A loop around an idle one ends by its own test once the inner one is gone, so the pass goes over the function again until it removes none. It removes branches and the time their trips took, so it breaks constant time and skips every function that requires it.
