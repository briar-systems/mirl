[mirl](../README.md) / [machine](README.md) / **tie**

# mirl.machine.tie

the forms a tied instruction may take, which selection states and allocation chooses among

selection knows which forms of one operation a target has, as the 231, 213 and 132 forms of x86's fused
multiply-add or the two orders of a commutative two-address op, and which of them tie a value that dies at the
instruction, so none of them copies it first. which one saves the copy into the register where the result is
wanted depends on where the operands and the result are placed, which allocation alone knows. so selection emits
one of those forms and states the others beside it as a choice, and allocation picks one by the locations it gives
(doc/machine/select.md, doc/machine/alloc.md).

a choice names its instruction as selection emitted it, and each form as a row and a reading of that instruction's
operands: the form's operand `k` is the instruction's operand `take[k]`, a register, and its operand `tied` is that
register tied to the instruction's tied destination. form 0 is the instruction as it stands. every form is the same
operation on the same values, so a choice holds whatever steps rename the values its instruction names, as long as
its row and its operand positions stand.

Source: [`src/machine/tie.mach`](../../../src/machine/tie.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Form`](#form) | `rec` | one form of a tied instruction |
| [`Choice`](#choice) | `rec` | the forms a tied instruction may take, form 0 the one it stands in |

| Functions | |
| :--- | :--- |
| [`stands`](#stands) | whether instruction `d` stands as form 0 of choice `c` states it: its row, and a tie at the form's tied position |
| [`source`](#source) | the register form `f` of choice `c` ties, read from its instruction's operands `given` |
| [`operands`](#operands) | the operands of form `f` of choice `c`, read from its instruction's operands `given` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST` | `u32` | `4` | the most forms one choice holds |

## Types

### Form

```mach
pub rec Form {
    row:  *masc.core.row.Row;
    take: [mo.MAX_OPERANDS]u8;
    tied: u8;
}
```

one form of a tied instruction

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | its row |
| `take` | `[mo.MAX_OPERANDS]u8` | for each of its operands, the instruction's operand it reads |
| `tied` | `u8` | its tied operand's position |

### Choice

```mach
pub rec Choice {
    instruction: Instruction;
    count:       u32;
    forms:       [MOST]Form;
}
```

the forms a tied instruction may take, form 0 the one it stands in

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction, as selection emitted it |
| `count` | `u32` | how many forms |
| `forms` | `[MOST]Form` | the forms |

## Functions

### stands

```mach
pub fun stands(c: *Choice, d: *InstructionData) bool
```

whether instruction `d` stands as form 0 of choice `c` states it: its row, and a tie at the form's tied position

| Parameter | |
| :--- | :--- |
| `c` | the choice |
| `d` | its instruction |
| **returns** | whether it does |

### source

```mach
pub fun source(c: *Choice, f: u32, given: Slice[Operand]) opt[Register]
```

the register form `f` of choice `c` ties, read from its instruction's operands `given`

| Parameter | |
| :--- | :--- |
| `c` | the choice |
| `f` | the form |
| `given` | the instruction's operands, form 0's |
| **returns** | the register, none where the operand it reads is no register |

### operands

```mach
pub fun operands(c: *Choice, f: u32, given: Slice[Operand], out: *Operand) opt[Slice[Operand]]
```

the operands of form `f` of choice `c`, read from its instruction's operands `given`

| Parameter | |
| :--- | :--- |
| `c` | the choice |
| `f` | the form |
| `given` | the instruction's operands, form 0's, standing as `stands` says |
| `out` | room for as many operands as given |
| **returns** | the operands, none where one the form reads is no register |

