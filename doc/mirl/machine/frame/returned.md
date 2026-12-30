[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **returned**

# mirl.machine.frame.returned

the copies that slot sharing leaves going back to the slot they came from

a value spilled on both sides of an edge is copied from the slot of one to
the slot of the other, a reload and then a spill of the register it wrote.
where the two slots come to share storage (`mirl.machine.frame.share`), the
spill writes the slot the bytes it holds, so it is left out. the reload is
left out as well where every path writes its whole register again before
reading any part of it. rows answer by their footprints and implicit
operands (`mirl.machine.dead`). copies still stand here, so their sources
count as reads before any destination is written, and a destination ends
only the storage it names. a narrower load must fill the rest as well.
the footprint reads assigned address registers even before frame placement.
an unresolved name stops the search. a value binding record in the range the reload
reached, up to and including the record before such a write, loses the
register and any view sharing its storage.

ask together for the pairs of each register. in a block the searches from
those pairs are disjoint, since the next reload ends the search. past
the block, remember the answer from each block entry, and record each
reached prefix just once. for r registers of pairs this visits O(r (n + e))
instructions and edges at worst, for n instructions and e edges.

Source: [`src/machine/frame/returned.mach`](../../../../src/machine/frame/returned.mach)

Uses types from [`mirl.machine.frame.code`](code.md).

| Type | | |
| :--- | :--- | :--- |
| [`Move`](#move) | `rec` | a copy between a register and a slot |

| Functions | |
| :--- | :--- |
| [`moved`](#moved) | the move instruction `d` makes as pseudo `op` |
| [`passed`](#passed) | the reload at place `k` of a block's instructions `list` where the spill after it stores the register it wrote |
| [`leave_out`](#leave_out) | leave out of a located function each spill that writes a slot what a reload just read from it, and the reload where nothing reads its register, as the module header says |

---

## Types

### Move

```mach
pub rec Move {
    register: masc.core.register.Id;
    slot:     Slot;
}
```

a copy between a register and a slot

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `slot` | `Slot` | the slot |

## Functions

### moved

```mach
pub fun moved(d: *InstructionData, op: Pseudo) opt[Move]
```

the move instruction `d` makes as pseudo `op`

| Parameter | |
| :--- | :--- |
| `d` | the instruction |
| `op` | a reload or a spill |
| **returns** | its register and slot, none where it is not a plain move, has implicit effects or carries a label |

### passed

```mach
pub fun passed(f: *Function, list: Slice[Instruction], k: usize, into: *Slot) opt[Move]
```

the reload at place `k` of a block's instructions `list` where the spill after it stores the register it wrote

| Parameter | |
| :--- | :--- |
| `f` | the function, its registers located |
| `list` | the block's instructions |
| `k` | the place |
| `into` | filled with the slot the spill writes, where there is one |
| **returns** | the reload's register and slot, none where the two are no such pair |

### leave_out

```mach
pub fun leave_out(a: *std.allocator.Allocator, f: *Function, bound: *mirl.machine.frame.code.Admitted) err[std.allocator.Error]
```

leave out of a located function each spill that writes a slot what a reload just read from it, and the reload where
nothing reads its register, as the module header says

| Parameter | |
| :--- | :--- |
| `a` | the allocator the search works in |
| `f` | the function, its shared slots named by the slot they share, left as it was on a refusal |
| `bound` | the frame code of the located function |
| **returns** | ok, or the allocator's refusal |

