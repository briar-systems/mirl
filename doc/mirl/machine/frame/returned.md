[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **returned**

# mirl.machine.frame.returned

the copies that slot sharing leaves going back to the slot they came from

a value spilled on both sides of an edge is copied from the slot of one to
the slot of the other, a reload and then a spill of the register it wrote.
where the two slots come to share storage (`mirl.machine.frame.share`), the
spill writes the slot the bytes it holds, so it is left out. the reload is
left out as well where nothing reads its register after it: another copy of
the run it stands in writes the whole register before any reads part of it.
past the run, or at a copy naming a register that only overlaps it, the
reload stays. a value binding record that stands where the register no
longer holds the value then reads nothing.

both are read off the located function alone, by the two instructions and the
copies after them, so nothing here rests on what the allocator decided. each
register's reloads are followed only up to its next write, so with r
registers a run of n copies costs O(n r) at worst.

Source: [`src/machine/frame/returned.mach`](../../../../src/machine/frame/returned.mach)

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
| **returns** | its register and slot, none where it is another instruction or moves anything else |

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
pub fun leave_out(a: *std.allocator.Allocator, f: *Function) err[std.allocator.Error]
```

leave out of a located function each spill that writes a slot what a reload just read from it, and the reload where
nothing reads its register, as the module header says

| Parameter | |
| :--- | :--- |
| `a` | the allocator the search works in |
| `f` | the function, its shared slots named by the slot they share, left as it was on a refusal |
| **returns** | ok, or the allocator's refusal |

