[mirl](../README.md) / [fold](README.md) / **word**

# mirl.fold.word

multiword integers: the one arithmetic every integer width and float significand folds through

a number is a fixed run of words, low word first, wide enough for the exact
product of two of the widest integers and for a float's exact intermediate.
an operation at a width reads only the bits below it and gives zero above it.

Source: [`src/fold/word.mach`](../../../src/fold/word.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Wide`](#wide) | `def` | a number, low word first |

| Functions | |
| :--- | :--- |
| [`words`](#words) | the number of words in a number |
| [`capacity`](#capacity) | the number of bits in a number |
| [`zero`](#zero) | the number with every bit zero |
| [`small`](#small) | the number with the value of one word |
| [`of`](#of) | the number a list of words holds, low word first |
| [`words_for`](#words_for) | the words a width takes |
| [`bit`](#bit) | whether bit i is set |
| [`is_zero`](#is_zero) | whether every bit is zero |
| [`mask`](#mask) | the bits below a width, the rest zero |
| [`ones`](#ones) | every bit below a width set |
| [`sext`](#sext) | the bits below a width with bit width - 1 copied into every bit above |
| [`bit_not`](#bit_not) | the complement of every bit |
| [`bit_and`](#bit_and) | the bitwise and |
| [`bit_or`](#bit_or) | the bitwise or |
| [`bit_xor`](#bit_xor) | the bitwise exclusive or |
| [`add`](#add) | the sum, wrapping at the capacity |
| [`sub`](#sub) | the difference, wrapping at the capacity |
| [`neg`](#neg) | the two's complement negation, wrapping at the capacity |
| [`mul`](#mul) | the low capacity bits of the product |
| [`shl`](#shl) | the bits moved toward the top by n, zero for n at or past the capacity |
| [`shr`](#shr) | the bits moved toward the bottom by n, zero for n at or past the capacity |
| [`compare`](#compare) | the order of two numbers as unsigned: -1 below, 0 equal, 1 above |
| [`length`](#length) | the number of bits up to and including the highest set bit, zero for zero |
| [`lowest`](#lowest) | the position of the lowest set bit, the capacity for zero |
| [`count`](#count) | the number of set bits |
| [`divide`](#divide) | the unsigned quotient and remainder, the divisor nonzero |
| [`root`](#root) | the integer square root and its remainder |
| [`negative`](#negative) | whether a number at a width is negative read as signed |
| [`compare_signed`](#compare_signed) | the order of two numbers at a width read as signed: -1 below, 0 equal, 1 above |
| [`least`](#least) | the least signed value at a width: only the sign bit set |
| [`add_at`](#add_at) | the wrapping sum at a width |
| [`sub_at`](#sub_at) | the wrapping difference at a width |
| [`mul_at`](#mul_at) | the wrapping product at a width |
| [`div_u`](#div_u) | the unsigned quotient at a width, the divisor nonzero |
| [`rem_u`](#rem_u) | the unsigned remainder at a width, the divisor nonzero |
| [`div_wide_u`](#div_wide_u) | the unsigned quotient of a two-word dividend, its high word and its low word, by a word divisor at a width, the divisor nonzero and above the high word |
| [`mul_high_u`](#mul_high_u) | the high half of the exact product of two operands read as unsigned at a width, the bits from the width up |
| [`mul_high_s`](#mul_high_s) | the high half of the exact product of two operands read as signed at a width |
| [`mul_high_su`](#mul_high_su) | the high half of the exact product of the first operand read as signed and the second read as unsigned at a width |
| [`div_s`](#div_s) | the signed quotient at a width rounded toward zero, the divisor nonzero |
| [`rem_s`](#rem_s) | the signed remainder at a width with the sign of the dividend, the divisor nonzero |
| [`and_at`](#and_at) | the bitwise and at a width |
| [`or_at`](#or_at) | the bitwise or at a width |
| [`xor_at`](#xor_at) | the bitwise exclusive or at a width |
| [`logic_at`](#logic_at) | a function of three bits at each bit position at a width: bit i is bit `4a + 2b + c` of `truth`, where a, b and c are bit i of x, y and z, so it is the or of the minterms the table holds |
| [`min_s`](#min_s) | the lesser at a width read as signed |
| [`max_s`](#max_s) | the greater at a width read as signed |
| [`min_u`](#min_u) | the lesser at a width read as unsigned |
| [`max_u`](#max_u) | the greater at a width read as unsigned |
| [`shl_at`](#shl_at) | the left shift at a width by a count below it |
| [`shr_u`](#shr_u) | the logical right shift at a width by a count below it |
| [`rotl_at`](#rotl_at) | the left rotate at a width by a count taken modulo it |
| [`rotr_at`](#rotr_at) | the right rotate at a width by a count taken modulo it |
| [`shr_s`](#shr_s) | the arithmetic right shift at a width by a count below it |
| [`neg_at`](#neg_at) | the two's complement negation at a width |
| [`not_at`](#not_at) | the bitwise complement at a width |
| [`popcnt`](#popcnt) | the number of set bits at a width |
| [`bswap`](#bswap) | the bytes at a width, a whole number of bytes, in reverse order |
| [`clz`](#clz) | the number of leading zero bits at a width, the width for zero |
| [`ctz`](#ctz) | the number of trailing zero bits at a width, the width for zero |
| [`add_ov_s`](#add_ov_s) | the wrapping signed sum at a width, flagging a sum the width cannot hold |
| [`add_ov_u`](#add_ov_u) | the wrapping unsigned sum at a width, flagging a carry out |
| [`sub_ov_s`](#sub_ov_s) | the wrapping signed difference at a width, flagging one the width cannot hold |
| [`sub_ov_u`](#sub_ov_u) | the wrapping unsigned difference at a width, flagging a borrow |
| [`mul_ov_s`](#mul_ov_s) | the wrapping signed product at a width, flagging one the width cannot hold |
| [`mul_ov_u`](#mul_ov_u) | the wrapping unsigned product at a width, flagging one the width cannot hold |
| [`ext_u`](#ext_u) | integer extension from one width to a wider one, filling with zeros |
| [`ext_s`](#ext_s) | integer extension from one width to a wider one, filling with the sign |
| [`trunc`](#trunc) | integer truncation from one width to a narrower one, keeping the low bits |

---

## Types

### Wide

```mach
pub def Wide: [16]u64
```

a number, low word first

## Functions

### words

```mach
pub fun words() u32
```

the number of words in a number

### capacity

```mach
pub fun capacity() u32
```

the number of bits in a number

### zero

```mach
pub fun zero() Wide
```

the number with every bit zero

### small

```mach
pub fun small(v: u64) Wide
```

the number with the value of one word

### of

```mach
pub fun of(s: Slice[u64]) Wide
```

the number a list of words holds, low word first

### words_for

```mach
pub fun words_for(width: u32) u32
```

the words a width takes

### bit

```mach
pub fun bit(x: Wide, i: u32) bool
```

whether bit i is set

### is_zero

```mach
pub fun is_zero(x: Wide) bool
```

whether every bit is zero

### mask

```mach
pub fun mask(x: Wide, width: u32) Wide
```

the bits below a width, the rest zero

### ones

```mach
pub fun ones(width: u32) Wide
```

every bit below a width set

### sext

```mach
pub fun sext(x: Wide, width: u32) Wide
```

the bits below a width with bit width - 1 copied into every bit above

### bit_not

```mach
pub fun bit_not(x: Wide) Wide
```

the complement of every bit

### bit_and

```mach
pub fun bit_and(x: Wide, y: Wide) Wide
```

the bitwise and

### bit_or

```mach
pub fun bit_or(x: Wide, y: Wide) Wide
```

the bitwise or

### bit_xor

```mach
pub fun bit_xor(x: Wide, y: Wide) Wide
```

the bitwise exclusive or

### add

```mach
pub fun add(x: Wide, y: Wide) Wide
```

the sum, wrapping at the capacity

### sub

```mach
pub fun sub(x: Wide, y: Wide) Wide
```

the difference, wrapping at the capacity

### neg

```mach
pub fun neg(x: Wide) Wide
```

the two's complement negation, wrapping at the capacity

### mul

```mach
pub fun mul(x: Wide, y: Wide) Wide
```

the low capacity bits of the product

### shl

```mach
pub fun shl(x: Wide, n: u32) Wide
```

the bits moved toward the top by n, zero for n at or past the capacity

### shr

```mach
pub fun shr(x: Wide, n: u32) Wide
```

the bits moved toward the bottom by n, zero for n at or past the capacity

### compare

```mach
pub fun compare(x: Wide, y: Wide) i32
```

the order of two numbers as unsigned: -1 below, 0 equal, 1 above

### length

```mach
pub fun length(x: Wide) u32
```

the number of bits up to and including the highest set bit, zero for zero

### lowest

```mach
pub fun lowest(x: Wide) u32
```

the position of the lowest set bit, the capacity for zero

### count

```mach
pub fun count(x: Wide) u32
```

the number of set bits

### divide

```mach
pub fun divide(x: Wide, y: Wide, rem: *Wide) Wide
```

the unsigned quotient and remainder, the divisor nonzero

| Parameter | |
| :--- | :--- |
| `x` | the dividend |
| `y` | the divisor |
| `rem` | where the remainder is written |
| **returns** | the quotient |

### root

```mach
pub fun root(x: Wide, rem: *Wide) Wide
```

the integer square root and its remainder

| Parameter | |
| :--- | :--- |
| `x` | the radicand |
| `rem` | where x minus the root squared is written |
| **returns** | the greatest number whose square is at most x |

### negative

```mach
pub fun negative(x: Wide, width: u32) bool
```

whether a number at a width is negative read as signed

### compare_signed

```mach
pub fun compare_signed(x: Wide, y: Wide, width: u32) i32
```

the order of two numbers at a width read as signed: -1 below, 0 equal, 1 above

### least

```mach
pub fun least(width: u32) Wide
```

the least signed value at a width: only the sign bit set

### add_at

```mach
pub fun add_at(x: Wide, y: Wide, width: u32) Wide
```

the wrapping sum at a width

### sub_at

```mach
pub fun sub_at(x: Wide, y: Wide, width: u32) Wide
```

the wrapping difference at a width

### mul_at

```mach
pub fun mul_at(x: Wide, y: Wide, width: u32) Wide
```

the wrapping product at a width

### div_u

```mach
pub fun div_u(x: Wide, y: Wide, width: u32) Wide
```

the unsigned quotient at a width, the divisor nonzero

### rem_u

```mach
pub fun rem_u(x: Wide, y: Wide, width: u32) Wide
```

the unsigned remainder at a width, the divisor nonzero

### div_wide_u

```mach
pub fun div_wide_u(high: Wide, low: Wide, y: Wide, width: u32, rem: *Wide) Wide
```

the unsigned quotient of a two-word dividend, its high word and its low word,
by a word divisor at a width, the divisor nonzero and above the high word

| Parameter | |
| :--- | :--- |
| `high` | the high word of the dividend |
| `low` | the low word of the dividend |
| `y` | the divisor |
| `rem` | where the remainder is written |
| **returns** | the quotient |

### mul_high_u

```mach
pub fun mul_high_u(x: Wide, y: Wide, width: u32) Wide
```

the high half of the exact product of two operands read as unsigned at a
width, the bits from the width up

### mul_high_s

```mach
pub fun mul_high_s(x: Wide, y: Wide, width: u32) Wide
```

the high half of the exact product of two operands read as signed at a width

### mul_high_su

```mach
pub fun mul_high_su(x: Wide, y: Wide, width: u32) Wide
```

the high half of the exact product of the first operand read as signed and
the second read as unsigned at a width

### div_s

```mach
pub fun div_s(x: Wide, y: Wide, width: u32) Wide
```

the signed quotient at a width rounded toward zero, the divisor nonzero

### rem_s

```mach
pub fun rem_s(x: Wide, y: Wide, width: u32) Wide
```

the signed remainder at a width with the sign of the dividend, the divisor nonzero

### and_at

```mach
pub fun and_at(x: Wide, y: Wide, width: u32) Wide
```

the bitwise and at a width

### or_at

```mach
pub fun or_at(x: Wide, y: Wide, width: u32) Wide
```

the bitwise or at a width

### xor_at

```mach
pub fun xor_at(x: Wide, y: Wide, width: u32) Wide
```

the bitwise exclusive or at a width

### logic_at

```mach
pub fun logic_at(x: Wide, y: Wide, z: Wide, truth: u8, width: u32) Wide
```

a function of three bits at each bit position at a width: bit i is bit `4a + 2b + c` of `truth`, where a, b and c
are bit i of x, y and z, so it is the or of the minterms the table holds

### min_s

```mach
pub fun min_s(x: Wide, y: Wide, width: u32) Wide
```

the lesser at a width read as signed

### max_s

```mach
pub fun max_s(x: Wide, y: Wide, width: u32) Wide
```

the greater at a width read as signed

### min_u

```mach
pub fun min_u(x: Wide, y: Wide, width: u32) Wide
```

the lesser at a width read as unsigned

### max_u

```mach
pub fun max_u(x: Wide, y: Wide, width: u32) Wide
```

the greater at a width read as unsigned

### shl_at

```mach
pub fun shl_at(x: Wide, n: u32, width: u32) Wide
```

the left shift at a width by a count below it

### shr_u

```mach
pub fun shr_u(x: Wide, n: u32, width: u32) Wide
```

the logical right shift at a width by a count below it

### rotl_at

```mach
pub fun rotl_at(x: Wide, n: Wide, width: u32) Wide
```

the left rotate at a width by a count taken modulo it

### rotr_at

```mach
pub fun rotr_at(x: Wide, n: Wide, width: u32) Wide
```

the right rotate at a width by a count taken modulo it

### shr_s

```mach
pub fun shr_s(x: Wide, n: u32, width: u32) Wide
```

the arithmetic right shift at a width by a count below it

### neg_at

```mach
pub fun neg_at(x: Wide, width: u32) Wide
```

the two's complement negation at a width

### not_at

```mach
pub fun not_at(x: Wide, width: u32) Wide
```

the bitwise complement at a width

### popcnt

```mach
pub fun popcnt(x: Wide, width: u32) Wide
```

the number of set bits at a width

### bswap

```mach
pub fun bswap(x: Wide, width: u32) Wide
```

the bytes at a width, a whole number of bytes, in reverse order

### clz

```mach
pub fun clz(x: Wide, width: u32) Wide
```

the number of leading zero bits at a width, the width for zero

### ctz

```mach
pub fun ctz(x: Wide, width: u32) Wide
```

the number of trailing zero bits at a width, the width for zero

### add_ov_s

```mach
pub fun add_ov_s(x: Wide, y: Wide, width: u32, over: *bool) Wide
```

the wrapping signed sum at a width, flagging a sum the width cannot hold

### add_ov_u

```mach
pub fun add_ov_u(x: Wide, y: Wide, width: u32, over: *bool) Wide
```

the wrapping unsigned sum at a width, flagging a carry out

### sub_ov_s

```mach
pub fun sub_ov_s(x: Wide, y: Wide, width: u32, over: *bool) Wide
```

the wrapping signed difference at a width, flagging one the width cannot hold

### sub_ov_u

```mach
pub fun sub_ov_u(x: Wide, y: Wide, width: u32, over: *bool) Wide
```

the wrapping unsigned difference at a width, flagging a borrow

### mul_ov_s

```mach
pub fun mul_ov_s(x: Wide, y: Wide, width: u32, over: *bool) Wide
```

the wrapping signed product at a width, flagging one the width cannot hold

### mul_ov_u

```mach
pub fun mul_ov_u(x: Wide, y: Wide, width: u32, over: *bool) Wide
```

the wrapping unsigned product at a width, flagging one the width cannot hold

### ext_u

```mach
pub fun ext_u(x: Wide, from: u32, to: u32) Wide
```

integer extension from one width to a wider one, filling with zeros

### ext_s

```mach
pub fun ext_s(x: Wide, from: u32, to: u32) Wide
```

integer extension from one width to a wider one, filling with the sign

### trunc

```mach
pub fun trunc(x: Wide, from: u32, to: u32) Wide
```

integer truncation from one width to a narrower one, keeping the low bits

