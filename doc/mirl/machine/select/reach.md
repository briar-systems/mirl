[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **reach**

# mirl.machine.select.reach

the types a target reaches and the table check over them

a type has exactly one class, the one row of `holds` that admits it and
whose condition the build meets. the check names the types a target reaches
under the build and counts the rows admitting each, so it grows with the
types and rows and never pairs rows against rows.

Source: [`src/machine/select/reach.mach`](../../../../src/machine/select/reach.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.target.basis`](../../target/basis.md), [`mirl.target.record`](../../target/record.md), [`mirl.target.vector`](../../target/vector.md).

| Type | | |
| :--- | :--- | :--- |
| [`Packed`](#packed) | `rec` | a vector the target operates on |
| [`Reach`](#reach) | `tag` | a type described without a type table, so a refusal names it |
| [`Overlap`](#overlap) | `rec` | a type that two rows admit |
| [`Error`](#error) | `tag` | why the check refused |
| [`Admit`](#admit) | `rec` | how many rows admit a type, stopping at two |

| Functions | |
| :--- | :--- |
| [`admitting`](#admitting) | count the rows of `holds` that admit a type and whose condition the build meets |
| [`check`](#check) | check that every type a target reaches has exactly one row in a table the build meets |

---

## Types

### Packed

```mach
pub rec Packed {
    lane:  LaneType;
    lanes: u32;
}
```

a vector the target operates on

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `LaneType` | the lane type |
| `lanes` | `u32` | the lane count |

### Reach

```mach
pub tag Reach: u8 {
    integer: u32;
    float:   Format;
    pointer: u32;
    vector:  Packed;
}
```

a type described without a type table, so a refusal names it

| Case | Payload | |
| :--- | :--- | :--- |
| `integer` | `u32` | an integer of this width |
| `float` | `Format` | a float in this number format |
| `pointer` | `u32` | a pointer into this address space |
| `vector` | `Packed` | a vector |

### Overlap

```mach
pub rec Overlap {
    reach:  Reach;
    first:  u32;
    second: u32;
}
```

a type that two rows admit

| Field | Type | |
| :--- | :--- | :--- |
| `reach` | `Reach` | the type |
| `first` | `u32` | the first row that admits it |
| `second` | `u32` | the next row that admits it |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    types:     mirl.ir.type.table.Error;
    target:    mirl.target.record.Error;
    unit:      mirl.target.vector.Error;
    overlap:   Overlap;
    uncovered: Reach;
    condition: mirl.target.basis.Error;
}
```

why the check refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `types` | `mirl.ir.type.table.Error` | the type table refused a type |
| `target` | `mirl.target.record.Error` | the target leaves a declaration unstated |
| `unit` | `mirl.target.vector.Error` | a vector unit's condition was not read against the build |
| `overlap` | `Overlap` | a type is admitted by more than one row the build meets |
| `uncovered` | `Reach` | a type is admitted by no row the build meets |
| `condition` | `mirl.target.basis.Error` | a row's condition was not read against the build |

### Admit

```mach
pub rec Admit {
    count:  u32;
    first:  u32;
    second: u32;
}
```

how many rows admit a type, stopping at two

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | 0, 1, or 2 for any more than one |
| `first` | `u32` | the first row that admits it |
| `second` | `u32` | the second row that admits it |

## Functions

### admitting

```mach
pub fun admitting(t: *mirl.ir.type.table.Table, holds: Holds, ty: Type, ctx: opt[*masc.core.state.Context]) res[Admit, Error]
```

count the rows of `holds` that admit a type and whose condition the build meets

| Parameter | |
| :--- | :--- |
| `t` | the type table |
| `holds` | the rows |
| `ty` | the type |
| `ctx` | the build's context, none for a run with no build, under which only a row held always is met |
| **returns** | how many admit it, or the type table's refusal, or a condition that was not read |

### check

```mach
pub fun check(a: *std.allocator.Allocator, table: *Table, target: *Target, context: *masc.core.state.Context) err[Error]
```

check that every type a target reaches has exactly one row in a table the
build meets

| Parameter | |
| :--- | :--- |
| `a` | the allocator for the scratch storage |
| `table` | the table |
| `target` | the target |
| `context` | the build's selection under its architecture's state, nil for a run with no build, under which only an unconditional unit holds |
| **returns** | ok, or the first type with no row or with more than one |

