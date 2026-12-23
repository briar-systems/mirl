[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **rows**

# mirl.target.spirv.rows

what masc's typing states of the row a target op names: the typing itself,
which slots it makes a pointer's pointee and which execution models the op
runs in. everything here is read from the unit alone, so the module's passes
ask it before any function is emitted

Source: [`src/target/spirv/rows.mach`](../../../../src/target/spirv/rows.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Located`](#located) | `rec` | a target op's typing and the operands its set supplies before its own |

| Functions | |
| :--- | :--- |
| [`row_typing`](#row_typing) | the typing masc states for target op `d`, none for any other instruction or a row with none |
| [`executes_in`](#executes_in) | the execution models masc's typing states instruction `d` executes in, none for an instruction that is no target op or whose row states no models |
| [`executes`](#executes) | whether execution model `model` is one of the models `x` names |
| [`gives_pointee`](#gives_pointee) | whether form `f` makes its slot's type the type pointer slot `pointer` points to, as an atomic's value is what its pointer points to, an integer's signedness aside |

---

## Types

### Located

```mach
pub rec Located {
    typing: *masc.isa.spirv.typing.Typing;
    lead:   u32;
}
```

a target op's typing and the operands its set supplies before its own

| Field | Type | |
| :--- | :--- | :--- |
| `typing` | `*masc.isa.spirv.typing.Typing` | the typing of the op's row |
| `lead` | `u32` | the operands its set supplies before the op's own |

## Functions

### row_typing

```mach
pub fun row_typing(u: *Unit, d: *InstructionData) opt[Located]
```

the typing masc states for target op `d`, none for any other instruction or
a row with none

| Parameter | |
| :--- | :--- |
| `u` | the module's unit |
| `d` | the instruction |
| **returns** | the typing and the lead, none where there is none |

### executes_in

```mach
pub fun executes_in(u: *Unit, d: *InstructionData) opt[*masc.isa.spirv.typing.Executes]
```

the execution models masc's typing states instruction `d` executes in, none
for an instruction that is no target op or whose row states no models

| Parameter | |
| :--- | :--- |
| `u` | the module's unit |
| `d` | the instruction |
| **returns** | the execution models, none where none are stated |

### executes

```mach
pub fun executes(x: *masc.isa.spirv.typing.Executes, model: u64) bool
```

whether execution model `model` is one of the models `x` names

| Parameter | |
| :--- | :--- |
| `x` | the execution models a row states |
| `model` | the execution model |
| **returns** | true where x names model |

### gives_pointee

```mach
pub fun gives_pointee(f: *masc.isa.spirv.typing.Form, pointer: u32) bool
```

whether form `f` makes its slot's type the type pointer slot `pointer` points to, as an atomic's value is
what its pointer points to, an integer's signedness aside

| Parameter | |
| :--- | :--- |
| `f` | the form |
| `pointer` | the pointer slot |
| **returns** | true where f's slot has the pointee's type |

