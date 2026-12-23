[mirl](../README.md) / [ir](README.md) / **language**

# mirl.ir.language

source languages: what a module's code was written in, as its front end
states it, each a name and the code a debug producer writes for it

mirl states rows for the languages it knows. a front end may state a
language of its own as a record it makes, and a reader of the text form
resolves a name and code to mirl's row when they match one.

Source: [`src/ir/language.mach`](../../../src/ir/language.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Language`](#language) | `rec` | a source language |
| [`Resolved`](#resolved) | `tag` | what a name and code are among mirl's rows |

| Functions | |
| :--- | :--- |
| [`count`](#count) | how many rows mirl states |
| [`at`](#at) | mirl's row at a position |
| [`resolve`](#resolve) | resolve a name and code among mirl's rows |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MACH` | `Language` | `Language{...}` | mach takes DW_LANG_lo_user \| 'M', a code from the user range |
| `C` | `Language` | `Language{...}` |  |

## Types

### Language

```mach
pub rec Language {
    name:  View;
    dwarf: u16;
}
```

a source language

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | how the text form spells it |
| `dwarf` | `u16` | its DW_LANG code, from the user range when DWARF has none for it |

### Resolved

```mach
pub tag Resolved: u8 {
    row:      *Language;
    conflict: *Language;
    foreign;
}
```

what a name and code are among mirl's rows

| Case | Payload | |
| :--- | :--- | :--- |
| `row` | `*Language` | the row that states both |
| `conflict` | `*Language` | the row of the name, which states another code |
| `foreign` |  | no row has the name |

## Functions

### count

```mach
pub fun count() usize
```

how many rows mirl states

### at

```mach
pub fun at(index: usize) *Language
```

mirl's row at a position

### resolve

```mach
pub fun resolve(name: View, dwarf: u16) Resolved
```

resolve a name and code among mirl's rows

