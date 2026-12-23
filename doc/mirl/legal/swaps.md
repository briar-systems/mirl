[mirl](../README.md) / [legal](README.md) / **swaps**

# mirl.legal.swaps

atomics of two words made compare and exchange loops

a target that swaps two words atomically (`capability.Paired`), on a build meeting its condition, makes every
other atomic of an integer two of its words wide out of that swap, as risc-v's amocas.d on riscv32, x86-64's
cmpxchg16b and aarch64's casp or ldxp and stxp make an i64 or an i128. the pass runs ahead of the wide legalisation,
which splits the swap into `atomic.cmpxchg.words` and the loop's arithmetic into words, so the operations
themselves are the ir's:

- a load is a compare and exchange expecting zero and storing zero at its ordering for both outcomes, which
  writes zero only where zero is held, and gives the value held. it writes its location either way, so it faults
  on memory no store may reach and is no read that leaves the line alone. a native atomic load of two words, as
  some targets give under alignment or cpu rules, is not assumed.
- a store, and every read, modify and write, loads the value held plainly, volatile, so no pass merges or drops
  it, then loops: the new value is made from the value expected, as the operation states, and swapped in, the
  swap's failure giving the value held, which the next trip expects. the loop leaves once the swap stores, and a
  read, modify and write gives the value it expected, the one held before. the swap orders as the operation
  states when it stores and relaxed when it fails, as the failed trips make no access the program sees.

a compare and exchange is the wide legalisation's, and an atomic wider than two words stays for its refusal. the
loop branches on whether the swap stored, which reads the value held as the operation always did, so a function
held to constant time keeps its guarantee where its walk accepts the operation.

Source: [`src/legal/swaps.mach`](../../../src/legal/swaps.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SWAPS` | `Pass` | `Pass{...}` | the pass: it splits the block of each atomic it rewrites around a loop |

