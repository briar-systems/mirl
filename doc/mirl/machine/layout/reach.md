[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **reach**

# mirl.machine.layout.reach

reach before latch placement. bound the whole function, not just the loop:
swapping terminal blocks can stretch an edge to a third block. the bound
holds for every permutation, so later turns cannot invalidate an earlier one.

Source: [`src/machine/layout/reach.mach`](../../../../src/machine/layout/reach.mach)

| Functions | |
| :--- | :--- |
| [`proven`](#proven) | whether every local transfer can cross the entire emitted span in one instruction |

---

## Functions

### proven

```mach
pub fun proven(f: *Function, ctx: *masc.core.state.Context, target: *Isa, order: Slice[u32], loops: u32, line: u32) bool
```

whether every local transfer can cross the entire emitted span in one instruction

| Parameter | |
| :--- | :--- |
| `f` | the function after tail duplication, before dropping jumps or sharing copies |
| `ctx` | the context that selects each longer form |
| `target` | the target's instruction size and dispatch alignment |
| `order` | every block that stays, including cold code |
| `loops` | an upper bound on the number of alignments, one per loop |
| `line` | the loop fit boundary, 0 for none |
| **returns** | whether every permutation keeps all local branches within single-transfer reach |

