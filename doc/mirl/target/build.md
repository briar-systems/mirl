[mirl](../README.md) / [target](README.md) / **build**

# mirl.target.build

what a build holds of its target once the family serving it opened it

a build exists only once a family's open succeeds, so every field is
stated: the selection, every convention row of the target resolved through
it, mink's format registry, the family's selection table and what the family keeps of its own. it is made
in place, since the conventions point into the basis, and only the family
that opened it closes it.

Source: [`src/target/build.mach`](../../../src/target/build.mach)

Uses types from [`mirl.machine.select.rule`](../machine/select/rule.md).

| Type | | |
| :--- | :--- | :--- |
| [`Build`](#build) | `rec` | a build of a target |

| Functions | |
| :--- | :--- |
| [`default_row`](#default_row) | the target's default convention row, resolved |
| [`registers`](#registers) | the registers of the target's default convention row, nil for a row with no register file, which a register machine's build never has |
| [`index_of`](#index_of) | the index in `conventions` of the row a function type's convention picks, none when the target states no row of it |
| [`under`](#under) | the resolved row a function type's convention picks, none when the target states no row of it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_TABLE` | `opt[*mirl.machine.select.rule.Table]` | `opt[*rule.Table].none{...}` | no selection table, as a family that selects by none states of a build |

## Types

### Build

```mach
pub rec Build {
    basis:       Basis;
    conventions: Slice[Resolved];
    formats:     *mink.format.registry.Registry;
    table:       opt[*mirl.machine.select.rule.Table];
    state:       ptr;
}
```

a build of a target

| Field | Type | |
| :--- | :--- | :--- |
| `basis` | `Basis` | the one selection and context every consumer reads |
| `conventions` | `Slice[Resolved]` | every convention row of the target resolved through that context, its default first and then its other rows in order |
| `formats` | `*mink.format.registry.Registry` | mink's format registry, static, lent to whatever writes or reads an object of it |
| `table` | `opt[*mirl.machine.select.rule.Table]` | the selection table the family compiles with, which every widening of the basis shares, since a function's extensions change which of its rules the context admits and never the table. a lowering reads here which rules selection may choose. none for a family that selects by no table |
| `state` | `ptr` | what the family that opened the build keeps of its own, which only that family reads and gives back, nil when it keeps none |

## Functions

### default_row

```mach
pub fun default_row(b: *Build) *Resolved
```

the target's default convention row, resolved

### registers

```mach
pub fun registers(b: *Build) *Registers
```

the registers of the target's default convention row, nil for a row with
no register file, which a register machine's build never has

### index_of

```mach
pub fun index_of(b: *Build, name: opt[Calling]) opt[usize]
```

the index in `conventions` of the row a function type's convention picks,
none when the target states no row of it

### under

```mach
pub fun under(b: *Build, name: opt[Calling]) opt[*Resolved]
```

the resolved row a function type's convention picks, none when the target
states no row of it

