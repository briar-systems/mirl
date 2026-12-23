[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **switching**

# mirl.machine.select.engine.switching

making a timing switch opcode, which no rule of a table makes, as the steps masc's set states for it

Source: [`src/machine/select/engine/switching.mach`](../../../../../src/machine/select/engine/switching.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md).

| Functions | |
| :--- | :--- |
| [`switched`](#switched) | a timing switch opcode emitted into block `b` as the steps the set's switch of the state value it names states for it, in order |

---

## Functions

### switched

```mach
pub fun switched(st: *State, b: u32, at: mirl.ir.id.Instruction, md: Metadata) err[*Error]
```

a timing switch opcode emitted into block `b` as the steps the set's switch of the state value it names states for
it, in order. each operand of a step is the fixed value the step states, the virtual register of the saved word, the
read's result or the set's or the restore's operand, which must be of the class the switch saves its state in, or a
fresh virtual register of the class of the scratch register the step names, one for each scratch register of the
switch. a set that states no switch of the value refuses the opcode

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `b` | the block it is made in |
| `at` | the opcode |
| `md` | what each instruction made states |
| **returns** | ok, or why it was refused |

