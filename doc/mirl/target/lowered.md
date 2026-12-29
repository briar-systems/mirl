[mirl](../README.md) / [target](README.md) / **lowered**

# mirl.target.lowered

how a function's code computes a format the build holds no unit for in a wider one it holds

the half precision legalisation (`mirl.legal.half`) widens each operand of such a format, computes in the format
`mirl.target.basis.through` admits and narrows the result. this module decides what that takes and never makes it:
which conversions between the two formats are instructions, what each may do to a nan, and whether an operation on
lanes of the format is packed once its operands, its operation and its result are. a pass that packs an operation
ahead of the legalisation asks here (`packed`, `mask_lanes`), so what it packs the legalisation keeps packed.

an operation on lanes of such a format is packed where

- a sign operation, integer code on the encodings, is packed on integer lanes of the format's width
- a splat, build, shuffle, extract, insert or select, which moves encodings, is packed where the vectors it moves are
  held whole and it is packed on those lanes too, as the form it is
- an arithmetic operation widens its operands, computes and narrows its result, each packed. so a fused multiply-add
  of binary16, which computes in binary64, is packed only where one instruction narrows binary64 lanes to binary16
- a comparison or a conversion to an integer or to another format widens its operand and computes, each packed. a
  conversion to a format one instruction converts to is that instruction alone (`crosses`)
- a conversion from an integer converts to the wide format and narrows, each packed, where no integer is made one the
  wide format holds first (`trims`)
- a conversion to or from integers narrower than the wide format, where no unit converts between the two, goes
  through signed integers as wide as that format (`integer_bits`)
- a conversion from another format narrows from that format by one instruction, never through a third

a widening is packed as one conversion instruction, or between two formats of one exponent field as a zero extension
and a shift of the encoding, and a narrowing as one conversion instruction. an instruction quiets a nan, so it widens
no operand of an operation whose format tells a signalling nan operand from a quiet one (`operand`).

Source: [`src/target/lowered.mach`](../../../src/target/lowered.mach)

Uses types from [`mirl.ir.type.format`](../ir/type/format.md).

| Type | | |
| :--- | :--- | :--- |
| [`Nan`](#nan) | `tag` | how a nan a widening or a narrowing gives is made |

| Functions | |
| :--- | :--- |
| [`wider`](#wider) | the format an operation of a format is computed in: none for a format the build holds, and for one no held format admits the operation of (`mirl.target.basis.through`) |
| [`narrowed`](#narrowed) | how the narrowing back to a format makes a nan its operation gave, as the target's row of the format states it |
| [`converted`](#converted) | the nan a conversion between a lowered format and another gives, read from the held row of the other |
| [`operand`](#operand) | how a nan operand of an operation computed in a held format is widened to it: freely where the format's rule gives one nan for every nan, or the operand's own quieted, whether as the first of several or the only one, and kept where it gives a signalling operand ahead of a quiet one |
| [`converts`](#converts) | whether the build widens a narrow format to a wide one it holds, or narrows the wide one to it, by an instruction that makes a nan so |
| [`same_exponents`](#same_exponents) | whether two formats have one exponent field, so an encoding of the wide one is the narrow one's and more significand bits after it, a subnormal's too |
| [`shifts`](#shifts) | whether a widening is a shift of the encoding: the formats have one exponent field, and the nan may keep its bits |
| [`trims`](#trims) | whether an integer of `bits` value bits, its sign apart, is made one the wide format holds before it is converted there and narrowed: the wide format does not hold every such integer, and one past those it holds is no infinity of the narrow format |
| [`crosses`](#crosses) | whether a conversion from a lowered format to another one is one instruction, which the legalisation then takes in place of a widening to the format computed in and a conversion of that |
| [`integer_bits`](#integer_bits) | the width of the integers a conversion between integer lanes and lanes of a held format is made at, packed: the integers' own where a unit converts between the two, and otherwise, for integers narrower than the format, the format's width where the integers are extended to it and converted as signed ones, or the format is converted to signed ones, each held to the range of the narrow integers and truncated, all packed |
| [`held_whole`](#held_whole) | whether a unit holds a vector of `lanes` lanes whole, the piece a function's code splits it to |
| [`takes_order`](#takes_order) | whether a function's code takes a shuffle by a rule that depends on no value (`mirl.target.vector.takes_order`), of lanes of a format it computes elsewhere as their encodings |
| [`packed`](#packed) | whether a function's code computes an operation packed, over lanes the build holds as one unit does it (`mirl.target.vector.packed_any`), and over lanes of a format it computes elsewhere once legalised |
| [`price`](#price) | what an operation a function's code computes packed takes (`packed`): over lanes the build holds what its row states, and over lanes of a format it computes elsewhere one instruction either way, since the code takes the same steps for one lane as for a vector of them |
| [`scalar_length`](#scalar_length) | the instructions one lane of an operation takes as a scalar, one where its lanes are of a format the build computes elsewhere, as `price` counts it |
| [`price_mask`](#price_mask) | what a comparison and the widening of its mask take as one operation (`mask_lanes`), as `price` counts it |
| [`mask_lanes`](#mask_lanes) | the width of the integer lanes a function's code widens a comparison's mask to with the comparison as one operation, as a unit that widens its masks does: as wide as the lanes compared, or for lanes of a format the build computes elsewhere as wide as those it compares, where a truncation to lanes as wide as the format's own is packed too |

---

## Types

### Nan

```mach
pub tag Nan: u8 {
    kept;
    free;
    quiet;
    canonical;
}
```

how a nan a widening or a narrowing gives is made

| Case | Payload | |
| :--- | :--- | :--- |
| `kept` |  | every bit kept, of an operand whose operation tells a signalling nan from a quiet one |
| `free` |  | kept or quieted, whichever takes less, as what reads the value gives the same for both |
| `quiet` |  | quieted, its sign and payload kept |
| `canonical` |  | the canonical nan |

## Functions

### wider

```mach
pub fun wider(a: *Asked, f: Format, fused: bool) res[opt[Format], Error]
```

the format an operation of a format is computed in: none for a format the build holds, and for one no held format
admits the operation of (`mirl.target.basis.through`)

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `f` | the format |
| `fused` | a fused multiply-add's, any other operation's otherwise |
| **returns** | the format, or why a row's condition could not be read |

### narrowed

```mach
pub fun narrowed(a: *Asked, f: Format, nan: Nan) opt[Nan]
```

how the narrowing back to a format makes a nan its operation gave, as the target's row of the format states it

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `f` | the format |
| `nan` | the nan the operation gives where the row keeps it |
| **returns** | that one, the canonical nan where the narrowing makes every nan that, or none where no row states either |

### converted

```mach
pub fun converted(a: *Asked, other: Format) res[Nan, Error]
```

the nan a conversion between a lowered format and another gives, read from the held row of the other

### operand

```mach
pub fun operand(a: *Asked, wide: Format, count: usize) res[Nan, Error]
```

how a nan operand of an operation computed in a held format is widened to it: freely where the format's rule gives one
nan for every nan, or the operand's own quieted, whether as the first of several or the only one, and kept where it
gives a signalling operand ahead of a quiet one

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `wide` | the held format |
| `count` | how many operands the operation has |
| **returns** | how, or why a row's condition could not be read |

### converts

```mach
pub fun converts(a: *Asked, narrow: Format, wide: Format, widens: bool, nan: Nan, lanes: u32) res[bool, Error]
```

whether the build widens a narrow format to a wide one it holds, or narrows the wide one to it, by an instruction that
makes a nan so

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `narrow` | the format the build holds no unit for |
| `wide` | the format it holds |
| `widens` | whether the conversion is to the wide one |
| `nan` | how the conversion must make a nan |
| `lanes` | the lanes of a vector it converts packed, zero for a scalar |
| **returns** | whether it does, or why a condition could not be read |

### same_exponents

```mach
pub fun same_exponents(n: mirl.ir.type.format.Binary, x: mirl.ir.type.format.Binary) bool
```

whether two formats have one exponent field, so an encoding of the wide one is the narrow one's and more significand
bits after it, a subnormal's too

### shifts

```mach
pub fun shifts(narrow: Format, wide: Format, nan: Nan) bool
```

whether a widening is a shift of the encoding: the formats have one exponent field, and the nan may keep its bits

### trims

```mach
pub fun trims(wide: Format, narrow: Format, bits: u32) bool
```

whether an integer of `bits` value bits, its sign apart, is made one the wide format holds before it is converted
there and narrowed: the wide format does not hold every such integer, and one past those it holds is no infinity of
the narrow format

### crosses

```mach
pub fun crosses(a: *Asked, from: Format, to: Format, lanes: u32) res[bool, Error]
```

whether a conversion from a lowered format to another one is one instruction, which the legalisation then takes in
place of a widening to the format computed in and a conversion of that

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `from` | the lowered format |
| `to` | the other, which the build holds |
| `lanes` | the lanes of a vector it converts packed, zero for a scalar |
| **returns** | whether it is, or why a condition could not be read |

### integer_bits

```mach
pub fun integer_bits(a: *Asked, code: Opcode, lane: LaneType, wide: Format, lanes: u32) res[u32, Error]
```

the width of the integers a conversion between integer lanes and lanes of a held format is made at, packed: the
integers' own where a unit converts between the two, and otherwise, for integers narrower than the format, the format's
width where the integers are extended to it and converted as signed ones, or the format is converted to signed ones,
each held to the range of the narrow integers and truncated, all packed. an extended integer has the narrow one's value
and is never past the wide type's sign, and a saturating conversion held to a range within its own saturates to that
range, a nan zero in both

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `code` | the conversion, from or to an integer |
| `lane` | the integer lanes |
| `wide` | the held format |
| `lanes` | how many |
| **returns** | the width, zero where the conversion is not packed, or why a condition or a width could not be read |

### held_whole

```mach
pub fun held_whole(a: *Asked, lane: LaneType, lanes: u32) res[bool, Error]
```

whether a unit holds a vector of `lanes` lanes whole, the piece a function's code splits it to

### takes_order

```mach
pub fun takes_order(a: *Asked, lane: LaneType, named: Form, s: *Shuffle) res[bool, Error]
```

whether a function's code takes a shuffle by a rule that depends on no value (`mirl.target.vector.takes_order`), of
lanes of a format it computes elsewhere as their encodings

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `lane` | the lane type |
| `named` | the form the shuffle is computed as |
| `s` | the shuffle |
| **returns** | whether it does, or why a condition could not be read |

### packed

```mach
pub fun packed(a: *Asked, code: Opcode, named: Form, lane: LaneType, to: LaneType, lanes: Slice[LaneType], counts: Slice[u32]) res[bool, Error]
```

whether a function's code computes an operation packed, over lanes the build holds as one unit does it
(`mirl.target.vector.packed_any`), and over lanes of a format it computes elsewhere once legalised

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lanes it reads |
| `to` | the lanes a conversion gives, lane for any other operation |
| `lanes` | the lane type of each vector it reads and gives, a mask's condition among them |
| `counts` | the lane count of each, one for each lane type |
| **returns** | whether it does, or why a condition or a width could not be read |

### price

```mach
pub fun price(a: *Asked, code: Opcode, named: Form, lane: LaneType, to: LaneType, lanes: Slice[LaneType], counts: Slice[u32]) res[opt[Price], Error]
```

what an operation a function's code computes packed takes (`packed`): over lanes the build holds what its row states,
and over lanes of a format it computes elsewhere one instruction either way, since the code takes the same steps
for one lane as for a vector of them

### scalar_length

```mach
pub fun scalar_length(a: *Asked, code: Opcode, lane: LaneType, to: LaneType) res[u32, Error]
```

the instructions one lane of an operation takes as a scalar, one where its lanes are of a format the build computes
elsewhere, as `price` counts it

### price_mask

```mach
pub fun price_mask(a: *Asked, code: Opcode, lane: LaneType, lanes: u32) res[opt[Price], Error]
```

what a comparison and the widening of its mask take as one operation (`mask_lanes`), as `price` counts it

### mask_lanes

```mach
pub fun mask_lanes(a: *Asked, code: Opcode, lane: LaneType, lanes: u32) res[opt[u32], Error]
```

the width of the integer lanes a function's code widens a comparison's mask to with the comparison as one operation,
as a unit that widens its masks does: as wide as the lanes compared, or for lanes of a format the build computes
elsewhere as wide as those it compares, where a truncation to lanes as wide as the format's own is packed too

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `code` | the comparison |
| `lane` | the lanes it compares |
| `lanes` | how many |
| **returns** | the width, none where no unit does, or why a condition or a width could not be read |

