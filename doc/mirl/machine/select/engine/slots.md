[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **slots**

# mirl.machine.select.engine.slots

making the loads, stores, addresses and markers of stack slots, each as a pseudo that names its slot

no rule makes these: `mirl.machine.select.engine.choose` finds which bytes of which slot a load, a store or an
address reaches, and a marker names its alloca itself.

Source: [`src/machine/select/engine/slots.mach`](../../../../../src/machine/select/engine/slots.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`slot_move`](#slot_move) | a load or a store of bytes of a stack slot, as the reload or the spill it is |
| [`slot_offset`](#slot_offset) | an address in a stack slot, `at`, as the address of its slot at its displacement |
| [`marked`](#marked) | a marker of where an alloca's storage begins or ends, as the pseudo of its frame slot |

---

## Functions

### slot_move

```mach
pub fun slot_move(st: *State, b: u32, at: mirl.ir.id.Instruction, in: Inside, md: Metadata) err[*Error]
```

a load or a store of bytes of a stack slot, as the reload or the spill it is

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block it is made in |
| `at` | the load or the store |
| `in` | the bytes it reaches, by their alloca and offset |
| `md` | what the instruction made states, but for its secret mark, its register's where it moves one |
| **returns** | ok, or why it was refused |

### slot_offset

```mach
pub fun slot_offset(st: *State, b: u32, at: mirl.ir.id.Instruction, in: Inside, md: Metadata) err[*Error]
```

an address in a stack slot, `at`, as the address of its slot at its displacement

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block it is made in |
| `at` | the instruction whose result the address is |
| `in` | the bytes it reaches, by their alloca and offset |
| `md` | what the instruction made states, but for its flags and its secret mark, as an address is public |
| **returns** | ok, or why it was refused |

### marked

```mach
pub fun marked(st: *State, b: u32, at: mirl.ir.id.Instruction, md: Metadata) err[*Error]
```

a marker of where an alloca's storage begins or ends, as the pseudo of its frame slot

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block it is made in |
| `at` | the marker, whose operand is the alloca's result |
| `md` | what the instruction made states, but for its flags and its secret mark |
| **returns** | ok, or why it was refused |

