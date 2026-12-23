[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **operand**

# mirl.target.spirv.operand

the slot each value takes for one operand of a target op's row: an id, an
enumerant with the params it brings or a number written inline, and what
the operand is to the order the row states, held to the values vulkan
admits of a scope or semantics

Source: [`src/target/spirv/operand.mach`](../../../../src/target/spirv/operand.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Role`](#role) | `tag` | what an operand of a row is to the order it states, each but a value an id a constant must give |
| [`Bringing`](#bringing) | `rec` | the last enumerant value a call passes, which every argument past the row's operands is refused against, as operands it does not bring |

| Functions | |
| :--- | :--- |
| [`role_of`](#role_of) | what operand `j` of a row, by its index among the row's operands, is to the order the row states |
| [`op_operand`](#op_operand) | the slot a value takes for one operand of a target op's row: its id, the pointer it is, or the integer constant it is for a constant id, an immediate, an enumerant or a number written inline |

---

## Types

### Role

```mach
pub tag Role: u8 {
    value;
    scope;
    semantics;
    execution;
    constant;
}
```

what an operand of a row is to the order it states, each but a value an id
a constant must give

| Case | Payload | |
| :--- | :--- | :--- |
| `value` |  | no part of its order |
| `scope` |  | its memory scope |
| `semantics` |  | its memory semantics, or those of a compare and exchange that fails |
| `execution` |  | its execution scope |
| `constant` |  | an operand an enumerant brings or the row's typing states that must be a constant, a scalar or a vector of them |

### Bringing

```mach
pub rec Bringing {
    operand:   u32;
    value:     u32;
    brings:    u32;
    chosen:    bool;
    constants: u32;
}
```

the last enumerant value a call passes, which every argument past the row's
operands is refused against, as operands it does not bring

| Field | Type | |
| :--- | :--- | :--- |
| `operand` | `u32` | the enumerant's argument, from zero |
| `value` | `u32` | its value |
| `brings` | `u32` | the operands it brings |
| `chosen` | `bool` | whether the call passes one |
| `constants` | `u32` | the mask bits whose params must be constants |

## Functions

### role_of

```mach
pub fun role_of(r: *masc.core.row.Row, j: u32) Role
```

what operand `j` of a row, by its index among the row's operands, is to the
order the row states

| Parameter | |
| :--- | :--- |
| `r` | the row |
| `j` | the operand's index among the row's operands |
| **returns** | its role |

### op_operand

```mach
pub fun op_operand(e: *Emitter, i: Instruction, d: *InstructionData, x: *masc.core.operand.Operand, role: Role, taken: *usize, brought: *Bringing) Slot
```

the slot a value takes for one operand of a target op's row: its id, the
pointer it is, or the integer constant it is for a constant id, an
immediate, an enumerant or a number written inline. an enumerant takes the
params of the members its value names after it, as the row's own operands
do. a value where a constant is asked, or an enumerant value its operand
does not admit, is refused naming the argument. a memory scope and memory
semantics are held to the module's memory model

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |
| `d` | the instruction's data |
| `x` | the row's operand |
| `role` | what the operand is to the order the row states |
| `taken` | the call's next argument, moved past those this one takes |
| `brought` | set to the last enumerant value passed and what it brings |
| **returns** | the slot, none where the argument was refused |

