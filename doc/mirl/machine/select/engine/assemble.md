[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **assemble**

# mirl.machine.select.engine.assemble

making an inline assembly item as one machine instruction: its operands offered to masc, the block masc parsed placed
at registers, slots and constants, and its results given back after it

Source: [`src/machine/select/engine/assemble.mach`](../../../../../src/machine/select/engine/assemble.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`assemble`](#assemble) | an inline assembly item emitted into block `b` as one instruction of the block masc parsed: each operand of the block at a virtual register of its class, tied where it reads and writes one, the frame slot of an alloca it reaches memory through, an address based in the register any other pointer is in, or the constant it binds, and what the block itself reads and writes as the instruction's implicit locations |

---

## Functions

### assemble

```mach
pub fun assemble(st: *State, b: u32, at: mirl.ir.id.Instruction, md: Metadata) err[*Error]
```

an inline assembly item emitted into block `b` as one instruction of the
block masc parsed: each operand of the block at a virtual register of its
class, tied where it reads and writes one, the frame slot of an alloca it
reaches memory through, an address based in the register any other pointer
is in, or the constant it binds, and what the block
itself reads and writes as the instruction's implicit locations. a block
that calls leaves undefined what a callee under the function's own row does

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block it is made in |
| `at` | the item |
| `md` | what the instruction made, and each copy, spill and reload about it, states |
| **returns** | ok, or why it was refused |

