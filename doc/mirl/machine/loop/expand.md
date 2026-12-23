[mirl](../../README.md) / [machine](../README.md) / [loop](README.md) / **expand**

# mirl.machine.loop.expand

the expansion of a framed function's loops into their steps

this runs after the frame and the lowering of copies, where every operand of
a loop is a register location or, at a parameter, an immediate, and before
block layout. a loop's steps take its operands where they name one, the
immediates of its formulas computed from its parameters, and its literals,
fixed registers and blocks where they name those. the block a loop stands in
ends with the steps before its body and the jump to the body, the body is a
block of its own ending in the jump to the block after it, and that block
opens with the steps after the body and holds every instruction that
followed the loop. so no instruction of another stage stands inside the
body, and layout, which never moves an instruction between blocks, keeps it
whole. a loop with no body writes its steps where it stands. every other
instruction is copied, and the call frame facts and origins follow the
instructions they name. the function changes only when every loop expands.

nothing here names a loop, a row or an architecture: every step is the
loop's row, read as data.

Source: [`src/machine/loop/expand.mach`](../../../../src/machine/loop/expand.mach)

Uses types from [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`At`](#at) | `rec` | an operand of a loop, by its position |
| [`Shape`](#shape) | `rec` | a loop that breaks the schema of a loop |
| [`Control`](#control) | `rec` | a loop whose jump's control turns on an operand that names no register |
| [`Error`](#error) | `tag` | why a function's loops were not expanded |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`expand`](#expand) | expand the loops of a framed function into their steps |

---

## Types

### At

```mach
pub rec At {
    at:       Instruction;
    position: u32;
}
```

an operand of a loop, by its position

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the loop |
| `position` | `u32` | the operand's position |

### Shape

```mach
pub rec Shape {
    at:   Instruction;
    what: str;
}
```

a loop that breaks the schema of a loop

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the loop |
| `what` | `str` | what it breaks |

### Control

```mach
pub rec Control {
    at:  Instruction;
    why: masc.core.query.Undecided;
}
```

a loop whose jump's control turns on an operand that names no register

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the loop |
| `why` | `masc.core.query.Undecided` | why its control is undecided |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    made:      mirl.machine.function.Error;
    shape:     Shape;
    operand:   At;
    label:     Instruction;
    implied:   Instruction;
    jump:      Instruction;
    undecided: Control;
}
```

why a function's loops were not expanded

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `made` | `mirl.machine.function.Error` | the function's maker refused an instruction or a block |
| `shape` | `Shape` | a loop that breaks the schema of a loop, naming what |
| `operand` | `At` | an operand of a loop that is no register location, or a parameter that is no immediate, by position |
| `label` | `Instruction` | a loop a partner names, which becomes many instructions |
| `implied` | `Instruction` | a loop that states locations beyond its operands, which its steps would not state |
| `jump` | `Instruction` | a loop whose jump does not go unconditionally to its target |
| `undecided` | `Control` | a loop whose jump's control turns on an operand that names no register |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### expand

```mach
pub fun expand(a: *std.allocator.Allocator, x: *Framed) err[Error]
```

expand the loops of a framed function into their steps

| Parameter | |
| :--- | :--- |
| `a` | the allocator the expanded function takes |
| `x` | the framed function, its copies lowered and every loop operand a register, replaced by the expanded one when every loop expands and unchanged when one is refused |
| **returns** | ok, or why a loop was not expanded |

