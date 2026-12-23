[mirl](../../README.md) / [ir](../README.md) / [type](README.md) / **format**

# mirl.ir.type.format

the number format table: one row per float format a type can name

a float type names a row and nothing else, so a new format is a new row
here and never a new case in the type table or a pass that reads it.

Source: [`src/ir/type/format.mach`](../../../../src/ir/type/format.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Format`](#format) | `def` | a row of the number format table, named by its index |
| [`Binary`](#binary) | `rec` | a binary encoding of sign, biased exponent and significand fields |
| [`Encoding`](#encoding) | `tag` | how a format lays out its bits |
| [`Rounding`](#rounding) | `tag` | the rounding rule a format's arithmetic applies by default |
| [`Nan`](#nan) | `tag` | which encodings are not a number and how they behave |
| [`Default`](#default) | `tag` | the nan an invalid operation gives where no operand is a nan, which a propagating target states where it differs from the positive canonical one |
| [`Priority`](#priority) | `tag` | which nan operand an operation propagates where several are nans |
| [`Fused`](#fused) | `tag` | the order a fused multiply-add's operands are taken in for the priority, the ir's being the first factor, the second and the addend |
| [`InvalidProduct`](#invalidproduct) | `tag` | the nan a fused multiply-add gives where its factors are an infinity and a zero, an invalid product, and its addend is a quiet nan, which ieee 754 leaves the target to choose |
| [`Propagation`](#propagation) | `rec` | how a propagating target chooses the nan it returns |
| [`Nans`](#nans) | `tag` | which not-a-number an operation returns |
| [`Row`](#row) | `rec` | one number format |

| Functions | |
| :--- | :--- |
| [`binary`](#binary-1) | the ieee 754 binary interchange format of a width |
| [`rows`](#rows) | the number of rows in the table |
| [`row`](#row-1) | the row a format names |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ROW_COUNT` | `u32` | `4` | the number of rows in the table |
| `BINARY16` | `Format` | `0` | ieee 754 binary16 |
| `BINARY32` | `Format` | `1` | ieee 754 binary32 |
| `BINARY64` | `Format` | `2` | ieee 754 binary64 |
| `BFLOAT16` | `Format` | `3` | bfloat16, the sign, exponent and top seven significand bits of a binary32 |

## Types

### Format

```mach
pub def Format: u32
```

a row of the number format table, named by its index

### Binary

```mach
pub rec Binary {
    sign:        u32;
    exponent:    u32;
    significand: u32;
    implicit:    bool;
    bias:        i32;
}
```

a binary encoding of sign, biased exponent and significand fields

| Field | Type | |
| :--- | :--- | :--- |
| `sign` | `u32` | bits of the sign field, zero for an unsigned format |
| `exponent` | `u32` | bits of the exponent field |
| `significand` | `u32` | stored bits of the significand field |
| `implicit` | `bool` | the leading significand bit is implicit rather than stored |
| `bias` | `i32` | the exponent bias |

### Encoding

```mach
pub tag Encoding: u8 {
    unstated;
    binary: Binary;
}
```

how a format lays out its bits

the zero case is unstated, so a row left zeroed reads as incomplete.

### Rounding

```mach
pub tag Rounding: u8 {
    unstated;
    nearest_even;
}
```

the rounding rule a format's arithmetic applies by default

### Nan

```mach
pub tag Nan: u8 {
    unstated;
    ieee;
}
```

which encodings are not a number and how they behave

a nan that float arithmetic gives has an unspecified sign and payload, and only
being a nan is defined. bit operations such as negation, absolute value, sign
copying and bitcast keep every bit.

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | none is stated |
| `ieee` |  | an all-ones exponent with a nonzero significand is a nan, quiet when the top stored significand bit is set and signalling otherwise |

### Default

```mach
pub tag Default: u8 {
    unstated;
    positive;
    negative;
}
```

the nan an invalid operation gives where no operand is a nan, which a
propagating target states where it differs from the positive canonical one

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | none is stated |
| `positive` |  | the positive canonical quiet nan, the quiet bit alone |
| `negative` |  | the quiet nan with its sign set and no payload, as sse's default nan, which intel calls the real indefinite |

### Priority

```mach
pub tag Priority: u8 {
    unstated;
    first;
    signalling;
}
```

which nan operand an operation propagates where several are nans

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | none is stated |
| `first` |  | the first nan operand, signalling or quiet, as sse returns it |
| `signalling` |  | the first signalling nan operand, else the first quiet one, as aarch64's fpprocessnans chooses |

### Fused

```mach
pub tag Fused: u8 {
    unstated;
    operands;
    addend;
    unordered;
}
```

the order a fused multiply-add's operands are taken in for the priority,
the ir's being the first factor, the second and the addend

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | none is stated |
| `operands` |  | the ir's order |
| `addend` |  | the addend first, then the factors, as aarch64's fpmuladd calls fpprocessnans3 |
| `unordered` |  | an order the target does not fix, as x86's fma forms, which take the ir's operands in whichever order the selection chose, so an fma with two or more nan operands is not folded |

### InvalidProduct

```mach
pub tag InvalidProduct: u8 {
    unstated;
    addend;
    default;
    unordered;
}
```

the nan a fused multiply-add gives where its factors are an infinity and a
zero, an invalid product, and its addend is a quiet nan, which ieee 754
leaves the target to choose

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | no row states it, a defect of the target |
| `addend` |  | the addend, as x86's fma forms, whose table of nan results (intel sdm volume 1, 14.5.2) gives the third operand |
| `default` |  | the default nan, as aarch64's fpmuladd. a signalling addend is still the one its priority gives |
| `unordered` |  | a choice the target does not fix, so such an fma is not folded |

### Propagation

```mach
pub rec Propagation {
    default:  Default;
    priority: Priority;
    fused:    Fused;
    product:  InvalidProduct;
}
```

how a propagating target chooses the nan it returns

| Field | Type | |
| :--- | :--- | :--- |
| `default` | `Default` | the nan an invalid operation gives where no operand is a nan |
| `priority` | `Priority` | which nan operand it gives, quieted, where one is |
| `fused` | `Fused` | the order a fused multiply-add's operands are taken in for it |
| `product` | `InvalidProduct` | the nan a fused multiply-add of an invalid product and a quiet nan gives |

### Nans

```mach
pub tag Nans: u8 {
    unstated;
    canonical;
    propagate: Propagation;
    unspecified;
}
```

which not-a-number an operation returns

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | none is stated |
| `canonical` |  | always the one canonical nan |
| `propagate` | `Propagation` | a nan operand, quieted, chosen by the priority, and the default nan an invalid operation gives |
| `unspecified` |  | some nan, whose sign and payload are not defined |

### Row

```mach
pub rec Row {
    name:     str;
    word:     str;
    width:    u32;
    encoding: Encoding;
    rounding: Rounding;
    nan:      Nan;
}
```

one number format

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the format's standard name, which names a helper of it |
| `word` | `str` | the word the text form spells the format's type with |
| `width` | `u32` | the format's width in bits |
| `encoding` | `Encoding` | the layout of those bits |
| `rounding` | `Rounding` | the default rounding rule |
| `nan` | `Nan` | the not-a-number rule |

## Functions

### binary

```mach
pub fun binary(width: u32) opt[Format]
```

the ieee 754 binary interchange format of a width

| Parameter | |
| :--- | :--- |
| `width` | the bits |
| **returns** | binary16, binary32 or binary64, none for any other width |

### rows

```mach
pub fun rows() u32
```

the number of rows in the table

### row

```mach
pub fun row(f: Format) opt[Row]
```

the row a format names

| Parameter | |
| :--- | :--- |
| `f` | the format |
| **returns** | its row, or none when f names no row |

