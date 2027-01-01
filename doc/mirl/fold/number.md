[mirl](../README.md) / [fold](README.md) / **number**

# mirl.fold.number

the arithmetic of numbers over the storage that holds them, one word or the folder's many

code that counts over numbers of any width is written once over their type `N`: one word (`u64`) for the widths of
at most `NARROW` bits, which nearly all are, or the folder's multiword number (`Wide`) for every width. each
operation here picks its arithmetic by `N` at compile time, and both give the same number wherever the width fits a
word, so a rule written over them says the same of either.

Source: [`src/fold/number.mach`](../../../src/fold/number.mach)

| Functions | |
| :--- | :--- |
| [`fits`](#fits) | whether an `N` holds the numbers of a width |
| [`of`](#of) | a multiword number as an `N`, which holds it |
| [`wide`](#wide) | an `N` as a multiword number |
| [`low`](#low) | the low word of a number |
| [`zero`](#zero) | the number with every bit zero |
| [`small`](#small) | the number with the value of one word |
| [`ones`](#ones) | every bit below a width set |
| [`least`](#least) | the least signed value at a width: only the sign bit set |
| [`is_zero`](#is_zero) | whether every bit is zero |
| [`compare`](#compare) | the order of two numbers as unsigned: -1 below, 0 equal, 1 above |
| [`length`](#length) | the number of bits up to and including the highest set bit, zero for zero |
| [`negative`](#negative) | whether a number at a width is negative read as signed |
| [`bit_xor`](#bit_xor) | the bits set in one of two numbers alone |
| [`add`](#add) | the sum, which the storage holds |
| [`sub`](#sub) | the difference, the second at most the first |
| [`add_at`](#add_at) | the wrapping sum at a width |
| [`sub_at`](#sub_at) | the wrapping difference at a width |
| [`neg_at`](#neg_at) | the two's complement negation at a width |
| [`add_over`](#add_over) | the wrapping unsigned sum at a width of two numbers within it, flagging a carry out |
| [`mul_over`](#mul_over) | the wrapping unsigned product at a width of two numbers within it, flagging one the width cannot hold |
| [`div`](#div) | the unsigned quotient at a width of two numbers within it, the divisor nonzero |
| [`shl_at`](#shl_at) | the left shift at a width by a count below it |
| [`shr`](#shr) | the bits moved toward the bottom by n, filling with zeros |
| [`shr_signed`](#shr_signed) | the arithmetic right shift at a width by a count below it |
| [`ext_signed`](#ext_signed) | extension from one width to a wider one, filling with the sign |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NARROW` | `u32` | `64` | the widest number one word holds |

## Functions

### fits

```mach
pub fun fits[N](width: u32) bool
```

whether an `N` holds the numbers of a width

### of

```mach
pub fun of[N](x: Wide) N
```

a multiword number as an `N`, which holds it

### wide

```mach
pub fun wide[N](x: N) Wide
```

an `N` as a multiword number

### low

```mach
pub fun low[N](x: N) u64
```

the low word of a number

### zero

```mach
pub fun zero[N]() N
```

the number with every bit zero

### small

```mach
pub fun small[N](v: u64) N
```

the number with the value of one word

### ones

```mach
pub fun ones[N](width: u32) N
```

every bit below a width set

### least

```mach
pub fun least[N](width: u32) N
```

the least signed value at a width: only the sign bit set

### is_zero

```mach
pub fun is_zero[N](x: N) bool
```

whether every bit is zero

### compare

```mach
pub fun compare[N](x: N, y: N) i32
```

the order of two numbers as unsigned: -1 below, 0 equal, 1 above

### length

```mach
pub fun length[N](x: N) u32
```

the number of bits up to and including the highest set bit, zero for zero

### negative

```mach
pub fun negative[N](x: N, width: u32) bool
```

whether a number at a width is negative read as signed

### bit_xor

```mach
pub fun bit_xor[N](x: N, y: N) N
```

the bits set in one of two numbers alone

### add

```mach
pub fun add[N](x: N, y: N) N
```

the sum, which the storage holds

### sub

```mach
pub fun sub[N](x: N, y: N) N
```

the difference, the second at most the first

### add_at

```mach
pub fun add_at[N](x: N, y: N, width: u32) N
```

the wrapping sum at a width

### sub_at

```mach
pub fun sub_at[N](x: N, y: N, width: u32) N
```

the wrapping difference at a width

### neg_at

```mach
pub fun neg_at[N](x: N, width: u32) N
```

the two's complement negation at a width

### add_over

```mach
pub fun add_over[N](x: N, y: N, width: u32, over: *bool) N
```

the wrapping unsigned sum at a width of two numbers within it, flagging a carry out

### mul_over

```mach
pub fun mul_over[N](x: N, y: N, width: u32, over: *bool) N
```

the wrapping unsigned product at a width of two numbers within it, flagging one the width cannot hold

### div

```mach
pub fun div[N](x: N, y: N, width: u32) N
```

the unsigned quotient at a width of two numbers within it, the divisor nonzero

### shl_at

```mach
pub fun shl_at[N](x: N, n: u32, width: u32) N
```

the left shift at a width by a count below it

### shr

```mach
pub fun shr[N](x: N, n: u32) N
```

the bits moved toward the bottom by n, filling with zeros

### shr_signed

```mach
pub fun shr_signed[N](x: N, n: u32, width: u32) N
```

the arithmetic right shift at a width by a count below it

### ext_signed

```mach
pub fun ext_signed[N](x: N, from: u32, to: u32) N
```

extension from one width to a wider one, filling with the sign

