[mirl](../README.md) / [fold](README.md) / **float**

# mirl.fold.float

soft float: every float operation over any binary number format, read from its row

a value is unpacked to a sign and an exact significand and exponent, an
operation computes its exact result or that result's leading bits and a
sticky bit, and one rounding packs it in the format. nothing here names a
format, so a new row of the number format table folds as it stands.

a nan operand gives itself quieted, the first such operand when several are,
or the first signalling one where the target's priority puts those first,
and an invalid operation gives the default nan, the format's canonical quiet
nan unless the target's propagating rule states a negative one. that is the
nan an operation computes, and `ruled` gives the one the target returns. a
commutative operation of two nans gives either, so `either_order` states
whether it has one answer.

Source: [`src/fold/float.mach`](../../../src/fold/float.mach)

Uses types from [`mirl.ir.type.format`](../ir/type/format.md).

| Type | | |
| :--- | :--- | :--- |
| [`Spec`](#spec) | `rec` | a binary number format as the folder computes in it |
| [`Ordering`](#ordering) | `tag` | how two values order |

| Functions | |
| :--- | :--- |
| [`spec`](#spec-1) | the spec of a number format row, none for an encoding the folder does not read |
| [`precision`](#precision) | the bits of the significand, its leading bit included |
| [`canonical`](#canonical) | the canonical quiet nan: positive, the quiet bit alone |
| [`ruled`](#ruled) | a computed result as the target returns it: a nan becomes the canonical one under a canonical rule and stays as computed under a propagating one, and has no bits under any other rule, so none |
| [`invalid`](#invalid) | the nan an invalid operation gives: the canonical one, or the negative quiet nan where the target propagates nans and states that default |
| [`either_order`](#either_order) | whether the nan an operation of two operands gives is the same with the operands exchanged, as a commutative operation needs of its fold: the ir gives its operands no order, so the instruction may read them in either |
| [`fadd`](#fadd) | the sum |
| [`fsub`](#fsub) | the difference |
| [`fmul`](#fmul) | the product |
| [`fdiv`](#fdiv) | the quotient |
| [`frem`](#frem) | the remainder of the quotient truncated toward zero, with the sign of the dividend |
| [`fmin`](#fmin) | the lesser, a nan when either is, and negative zero below positive zero |
| [`fmax`](#fmax) | the greater, a nan when either is, and positive zero above negative zero |
| [`fminnum`](#fminnum) | the lesser, the other operand when one is a nan |
| [`fmaxnum`](#fmaxnum) | the greater, the other operand when one is a nan |
| [`fcopysign`](#fcopysign) | the first operand with the sign of the second |
| [`fneg`](#fneg) | the sign flipped |
| [`fabs`](#fabs) | the sign cleared |
| [`fsqrt`](#fsqrt) | the square root |
| [`fused_ordered`](#fused_ordered) | whether the nan a fused multiply-add gives is the target's: false where two or more operands are nans and the target fixes no order among them, and where an invalid product meets a nan and it fixes neither |
| [`fma`](#fma) | first times second plus third, rounded once |
| [`ffloor`](#ffloor) | rounded toward negative infinity |
| [`fceil`](#fceil) | rounded toward positive infinity |
| [`fint`](#fint) | rounded toward zero |
| [`fnearest`](#fnearest) | rounded to the nearest integer, ties to even |
| [`order`](#order) | how two values order |
| [`convert`](#convert) | a value in one format converted to another, rounded once |
| [`from_integer`](#from_integer) | an integer of a width converted to the format, rounded once |
| [`to_integer`](#to_integer) | a value converted to an integer of a width: truncated toward zero, saturated at the width's range, and zero for a nan |

---

## Types

### Spec

```mach
pub rec Spec {
    width:    u32;
    signed:   bool;
    exponent: u32;
    fraction: u32;
    implicit: bool;
    bias:     i64;
    rounding: Rounding;
    nan:      Nan;
    nans:     Nans;
}
```

a binary number format as the folder computes in it

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u32` | bits of the encoding |
| `signed` | `bool` | the format has a sign bit |
| `exponent` | `u32` | bits of the exponent field |
| `fraction` | `u32` | bits of the significand below its leading bit |
| `implicit` | `bool` | the leading significand bit is not stored |
| `bias` | `i64` | the exponent bias |
| `rounding` | `Rounding` | the rounding rule its arithmetic applies |
| `nan` | `Nan` | its not-a-number rule |
| `nans` | `Nans` | the nan the target's operations in it return, unstated until the folder reads it from the target |

### Ordering

```mach
pub tag Ordering: u8 {
    unordered;
    less;
    equal;
    greater;
}
```

how two values order

| Case | Payload | |
| :--- | :--- | :--- |
| `unordered` |  | either is a nan |
| `less` |  | the first is below the second |
| `equal` |  | they are equal, a zero equal to a zero of either sign |
| `greater` |  | the first is above the second |

## Functions

### spec

```mach
pub fun spec(r: mirl.ir.type.format.Row) opt[Spec]
```

the spec of a number format row, none for an encoding the folder does not read

### precision

```mach
pub fun precision(s: *Spec) u32
```

the bits of the significand, its leading bit included

### canonical

```mach
pub fun canonical(s: *Spec) Wide
```

the canonical quiet nan: positive, the quiet bit alone

### ruled

```mach
pub fun ruled(s: *Spec, x: Wide) opt[Wide]
```

a computed result as the target returns it: a nan becomes the canonical one
under a canonical rule and stays as computed under a propagating one, and
has no bits under any other rule, so none

### invalid

```mach
pub fun invalid(s: *Spec) Wide
```

the nan an invalid operation gives: the canonical one, or the negative
quiet nan where the target propagates nans and states that default

### either_order

```mach
pub fun either_order(s: *Spec, a: Wide, b: Wide) bool
```

whether the nan an operation of two operands gives is the same with the
operands exchanged, as a commutative operation needs of its fold: the ir
gives its operands no order, so the instruction may read them in either.
only two nans of a target that propagates one can differ

### fadd

```mach
pub fun fadd(s: *Spec, a: Wide, b: Wide) Wide
```

the sum

### fsub

```mach
pub fun fsub(s: *Spec, a: Wide, b: Wide) Wide
```

the difference

### fmul

```mach
pub fun fmul(s: *Spec, a: Wide, b: Wide) Wide
```

the product

### fdiv

```mach
pub fun fdiv(s: *Spec, a: Wide, b: Wide) Wide
```

the quotient

### frem

```mach
pub fun frem(s: *Spec, a: Wide, b: Wide) Wide
```

the remainder of the quotient truncated toward zero, with the sign of the dividend

### fmin

```mach
pub fun fmin(s: *Spec, a: Wide, b: Wide) Wide
```

the lesser, a nan when either is, and negative zero below positive zero

### fmax

```mach
pub fun fmax(s: *Spec, a: Wide, b: Wide) Wide
```

the greater, a nan when either is, and positive zero above negative zero

### fminnum

```mach
pub fun fminnum(s: *Spec, a: Wide, b: Wide) Wide
```

the lesser, the other operand when one is a nan

### fmaxnum

```mach
pub fun fmaxnum(s: *Spec, a: Wide, b: Wide) Wide
```

the greater, the other operand when one is a nan

### fcopysign

```mach
pub fun fcopysign(s: *Spec, a: Wide, b: Wide) Wide
```

the first operand with the sign of the second

### fneg

```mach
pub fun fneg(s: *Spec, a: Wide) Wide
```

the sign flipped

### fabs

```mach
pub fun fabs(s: *Spec, a: Wide) Wide
```

the sign cleared

### fsqrt

```mach
pub fun fsqrt(s: *Spec, a: Wide) Wide
```

the square root

### fused_ordered

```mach
pub fun fused_ordered(s: *Spec, a: Wide, b: Wide, c: Wide) bool
```

whether the nan a fused multiply-add gives is the target's: false where two
or more operands are nans and the target fixes no order among them, and where
an invalid product meets a nan and it fixes neither

### fma

```mach
pub fun fma(s: *Spec, a: Wide, b: Wide, c: Wide) Wide
```

first times second plus third, rounded once

### ffloor

```mach
pub fun ffloor(s: *Spec, a: Wide) Wide
```

rounded toward negative infinity

### fceil

```mach
pub fun fceil(s: *Spec, a: Wide) Wide
```

rounded toward positive infinity

### fint

```mach
pub fun fint(s: *Spec, a: Wide) Wide
```

rounded toward zero

### fnearest

```mach
pub fun fnearest(s: *Spec, a: Wide) Wide
```

rounded to the nearest integer, ties to even

### order

```mach
pub fun order(s: *Spec, a: Wide, b: Wide) Ordering
```

how two values order

### convert

```mach
pub fun convert(from: *Spec, to: *Spec, a: Wide) Wide
```

a value in one format converted to another, rounded once

a nan keeps its sign and the top of its payload, quieted.

### from_integer

```mach
pub fun from_integer(to: *Spec, a: Wide, width: u32, signed: bool) Wide
```

an integer of a width converted to the format, rounded once

### to_integer

```mach
pub fun to_integer(from: *Spec, a: Wide, width: u32, signed: bool) Wide
```

a value converted to an integer of a width: truncated toward zero, saturated
at the width's range, and zero for a nan

