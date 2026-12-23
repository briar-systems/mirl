[mirl](../../README.md) / [legal](../README.md) / [helper](README.md) / **table**

# mirl.legal.helper.table

the helpers mirl delivers: the one table of their names and texts

a helper is an ordinary function of the module that calls it, written once
here in the ir text form with its widths and constants left as `$` names,
which the delivery fills in for the width, the number format and the target
it is asked for. a module holds each at most once, a merged definition and
hidden (mink.model.merged), its identity the version of its contract, so
every module's copy of a helper with one name is the same function and the
linker keeps one. the version changes when what a helper computes or how it
is called does, so copies a link would mix of two contracts are refused. it
is the source part of the identity, and its settings parts are zero. its
name is mirl's own: the prefix, the row's stem, the width and, for a
conversion, the number format, so no name a front end makes collides with
it. that makes a helper never replaceable: no definition of its name but
this text exists to replace it, so a caller's constant time model may trust
the body it sees.

each helper is written so its time depends on no value it is given but a
length: a division and a product run one step per bit, choosing with
selects or masks, a float remainder one step per exponent of its format, and
a conversion is straight line code. a copy or fill runs one step per byte of
its length. the shared routine of a copy or fill (`shared_copy`,
`shared_fill`) is the bulk legalisation's classes and loop, whose branches
read its length and addresses alone. its declaration states which parameters may carry a secret
(`#[secret_parameters]`), the rule a caller is checked by:

- a division, remainder or product takes both operands secret, which it
  computes on with selects and masks alone, and returns its result secret
  (`#[secret_result]`) where one of them is and public where neither is
  (`#[result_follows]`), as it is formed from them alone: it reads no
  memory and calls nothing, which the delivery checks of its text. a
  caller passing both by value takes its result as secret as they are
  (`mirl.ct.contract.follows`).
- a fill takes its byte secret and its address and length public, since the
  length decides how many steps it runs and the address where it stores,
  and its store states the byte secret.
- a copy takes its addresses and length public. what it copies reaches it in
  memory, and its loads and stores state their secrecy secret, so its walk
  takes every byte it copies as secret.
- a float and integer conversion and every soft float row take nothing
  secret. a float operation on a secret is refused before any helper is
  asked for, so a secret never reaches one, and should it, the declaration
  refuses the call.

no text declares its helper constant time: the delivery does, where a
constant-time function calls it (`mirl.legal.helper.deliver`). such a module
holds the helper local and walked, so no definition elsewhere in the link
stands for the copy its caller's walk read. a copy only code that requires
nothing calls is not walked, as such code trusts its callees.

the soft rows compute a float of a format the build holds no unit for on the
integer that is its encoding, with integer instructions alone, so they serve
a target with no float unit. each unpacks its operands into a sign, an
exponent and a significand with selects, computes the exact result or its
leading bits and a sticky bit, and calls the one rounding, the pack, which
rounds to nearest with ties to even. a division, a square root and a
remainder run a fixed count of steps for their format, so none branches on a
value. every nan an operation gives, conversions included, is the one `$nan`
the delivery fills in by the rule the target's row of the format states for
its helpers, see `mirl.target.capability.Lowered`. the key of an encoding, its
bits with every bit flipped where its sign is set and the sign bit set where
it is not, orders the numbers it encodes as unsigned integers, negative zero
below positive zero, which the bounds and the comparison read.

Source: [`src/legal/helper/table.mach`](../../../../src/legal/helper/table.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Operation`](#operation) | `tag` | what a helper does |
| [`Naming`](#naming) | `tag` | how a helper's name is made after its stem |
| [`Row`](#row) | `rec` | one helper |

| Functions | |
| :--- | :--- |
| [`bulk`](#bulk) | whether an operation is a copy or a fill, a helper's or the shared routine's |
| [`fills`](#fills) | whether an operation is a fill, which takes a byte where a copy takes its source |
| [`same`](#same) | whether two operations are the same |
| [`rows`](#rows) | every row, in order |
| [`row`](#row-1) | the row of an operation, none for one no helper does |
| [`standing`](#standing) | the row that stands in for an operation of `mirl.target.capability.OPTIONAL`, none for an operation no row stands in for |
| [`computing`](#computing) | the soft row that computes a float operation on encodings, none for an operation no soft row computes |
| [`extends`](#extends) | whether a row's narrow integers travel extended, which a text spells `$nx` |
| [`soft`](#soft) | whether a row computes on encodings |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PREFIX` | `str` | `"__mirl_"` | the prefix of every helper's name |

## Types

### Operation

```mach
pub tag Operation: u8 {
    unstated;
    quotient_u;
    quotient_s;
    remainder_u;
    remainder_s;
    to_float_u;
    to_float_s;
    to_integer_u;
    to_integer_s;
    copy;
    fill;
    shared_copy;
    shared_fill;
    product;
    remainder_f;
    fused;
    soft_pack;
    soft_add;
    soft_sub;
    soft_mul;
    soft_div;
    soft_sqrt;
    soft_fma;
    soft_min;
    soft_max;
    soft_minnum;
    soft_maxnum;
    soft_floor;
    soft_ceil;
    soft_trunc;
    soft_nearest;
    soft_remainder;
    soft_compare;
    soft_from_u;
    soft_from_s;
    soft_to_u;
    soft_to_s;
    soft_convert;
}
```

what a helper does

| Case | Payload | |
| :--- | :--- | :--- |
| `quotient_u` |  | the unsigned quotient of two integers |
| `quotient_s` |  | the signed quotient, from the unsigned one of the magnitudes |
| `remainder_u` |  | the unsigned remainder |
| `remainder_s` |  | the signed remainder, from the unsigned one of the magnitudes |
| `to_float_u` |  | an unsigned integer to a float, rounded once |
| `to_float_s` |  | a signed integer to a float, from the unsigned conversion |
| `to_integer_u` |  | a float to an unsigned integer, saturating, zero for a nan |
| `to_integer_s` |  | a float to a signed integer, from the unsigned conversion |
| `copy` |  | a copy of a run of bytes whose ranges may overlap |
| `fill` |  | a fill of a run of bytes with one byte |
| `product` |  | the low half of the product of two integers |
| `remainder_f` |  | the remainder of two floats, of the quotient truncated toward zero |
| `fused` |  | the fused multiply and add of three floats, rounded once |
| `soft_pack` |  | a sign, exponent and significand of an encoding rounded and packed into it soft_add .. soft_remainder: the float operation of the same name on encodings |
| `soft_compare` |  | how two encodings order, as a mask of less, equal, greater and unordered |
| `soft_from_u` |  | an unsigned integer to an encoding |
| `soft_from_s` |  | a signed integer to an encoding, from the unsigned conversion |
| `soft_to_u` |  | an encoding to an unsigned integer, saturating, zero for a nan |
| `soft_to_s` |  | an encoding to a signed integer, from the unsigned conversion |
| `soft_convert` |  | an encoding of one format to one of another |

### Naming

```mach
pub tag Naming: u8 {
    width;
    format;
    float;
    formats;
}
```

how a helper's name is made after its stem

| Case | Payload | |
| :--- | :--- | :--- |
| `width` |  | the width of its integer, or of its length |
| `format` |  | the width of its integer, then the name of its number format |
| `float` |  | the name of its number format alone |
| `formats` |  | the name of the format it converts from, then the one it converts to |

### Row

```mach
pub rec Row {
    operation: Operation;
    stem:      str;
    naming:    Naming;
    text:      str;
    paired:    str;
    calls:     Operation;
    stands:    opt[Opcode];
    computes:  opt[Opcode];
    contract:  u32;
}
```

one helper

| Field | Type | |
| :--- | :--- | :--- |
| `operation` | `Operation` | what it does |
| `stem` | `str` | its name between the prefix and the width |
| `naming` | `Naming` | what its name is made of after the stem |
| `text` | `str` | its text, to be filled in |
| `paired` | `str` | the text the delivery chooses in place of text for a want the first does not hold: a conversion to a float whose rounding needs the bits of two words, or a soft conversion from an integer wider than two words, nil for every other row |
| `calls` | `Operation` | the helper its text calls, unstated for none |
| `stands` | `opt[Opcode]` | the operation of `mirl.target.capability.OPTIONAL` it stands in for where a held format has no native form of it, none for a row the pass finds by its opcode's algebra, fold entry or operand roles |
| `computes` | `opt[Opcode]` | the float operation a soft row computes on encodings, none for a row the soft legalisation finds by its fold entry or for any other row |
| `contract` | `u32` | the version of what it computes and how it is called, its copies' identity, raised when either changes |

## Functions

### bulk

```mach
pub fun bulk(op: Operation) bool
```

whether an operation is a copy or a fill, a helper's or the shared routine's

### fills

```mach
pub fun fills(op: Operation) bool
```

whether an operation is a fill, which takes a byte where a copy takes its source

### same

```mach
pub fun same(a: Operation, b: Operation) bool
```

whether two operations are the same

### rows

```mach
pub fun rows() Slice[Row]
```

every row, in order

### row

```mach
pub fun row(op: Operation) opt[*Row]
```

the row of an operation, none for one no helper does

### standing

```mach
pub fun standing(code: Opcode) opt[*Row]
```

the row that stands in for an operation of `mirl.target.capability.OPTIONAL`, none for
an operation no row stands in for

### computing

```mach
pub fun computing(code: Opcode) opt[*Row]
```

the soft row that computes a float operation on encodings, none for an
operation no soft row computes

### extends

```mach
pub fun extends(op: Operation) bool
```

whether a row's narrow integers travel extended, which a text spells `$nx`

### soft

```mach
pub fun soft(op: Operation) bool
```

whether a row computes on encodings

