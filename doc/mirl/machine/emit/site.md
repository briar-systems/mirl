[mirl](../../README.md) / [machine](../README.md) / [emit](README.md) / **site**

# mirl.machine.emit.site

where an instruction the emission of a function stops at stands

Source: [`src/machine/emit/site.mach`](../../../../src/machine/emit/site.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md).

| Type | | |
| :--- | :--- | :--- |
| [`At`](#at) | `rec` | an instruction of a function being emitted, and an operand of it |

| Functions | |
| :--- | :--- |
| [`of`](#of) | instruction `i` of the code of function `f`, at operand `operand` or NO_OPERAND, with the source location it was built for |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_OPERAND` | `u32` | `instruction.NO_OPERAND` | no operand, for an instruction as a whole |

## Types

### At

```mach
pub rec At {
    function: mirl.ir.id.Function;
    at:       Instruction;
    operand:  u32;
    location: opt[Location];
}
```

an instruction of a function being emitted, and an operand of it

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function it is in |
| `at` | `Instruction` | the instruction |
| `operand` | `u32` | the operand position, NO_OPERAND for the instruction as a whole |
| `location` | `opt[Location]` | the source location the instruction was built for, none for none |

## Functions

### of

```mach
pub fun of(f: mirl.ir.id.Function, code: *Function, i: Instruction, operand: u32) At
```

instruction `i` of the code of function `f`, at operand `operand` or NO_OPERAND, with the source location it was built
for

