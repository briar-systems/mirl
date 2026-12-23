[mirl](../README.md) / [legal](README.md) / **recast**

# mirl.legal.recast

reinterpretations through a float of a format the build holds no unit for

such a float is held as the integer of its encoding everywhere but at a
function's boundary (mirl.legal.half), and the passes after that one that
move a value in integer pieces or words meet the encoding with a
reinterpretation into the float and one back out: the abi legalisation where
a piece in an integer register or in memory carries the float, the second
aggregates run where it moves a leaf as its encoding and the second vectors
run where it moves a lane so. no register class holds the float, so no
reinterpretation into it may reach selection. the pass runs after all three:
a pair of an integer made into the float and read back as the integer is the
integer, and a reinterpretation into the float nothing reads is taken out.
what it leaves is a float the convention keeps at a boundary in a register
that holds it, as x86-64's binary16 in an xmm register. nothing it does
branches or reads a value, so it keeps constant time.

Source: [`src/legal/recast.mach`](../../../src/legal/recast.mach)

Uses types from [`mirl.ir.module`](../ir/module.md).

| Functions | |
| :--- | :--- |
| [`unheld`](#unheld) | whether a type is a float of a format the build holds no unit for |
| [`unheld_format`](#unheld_format) | whether the build holds no unit for a number format |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RECASTS` | `Pass` | `Pass{...}` | the pass: it takes instructions out and never touches an edge or a block |

## Functions

### unheld

```mach
pub fun unheld(m: *mirl.ir.module.Module, b: opt[*Basis], c: *Capabilities, ty: Type) bool
```

whether a type is a float of a format the build holds no unit for

### unheld_format

```mach
pub fun unheld_format(b: opt[*Basis], c: *Capabilities, f: Format) bool
```

whether the build holds no unit for a number format

