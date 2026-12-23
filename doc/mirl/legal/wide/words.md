[mirl](../../README.md) / [legal](../README.md) / [wide](README.md) / **words**

# mirl.legal.wide.words

the words of a wide integer and the word operations its splitting is made of

an integer wider than the widest width the target's arithmetic runs at is
held as words of that width, low word first. a word that is the constant zero
is known as one, and an operation on it makes nothing it can answer without,
so an extension's words or a constant's cost nothing where they are read.

a carry or a borrow is the flag of the overflow form of the word operation,
which is the ir's own carry: selection gives it the target's add or subtract
with carry where it has one and a comparison where it has none. the high half
of the product of two words is the ir's high multiply, which the target's
multiply forms select and the multiply forms legalisation builds where it has
none. nothing here branches or reads a value to decide anything.

a failure is kept, the first one, and every call after it answers a stand-in,
as the builder does, so a rewrite reads it once at its end.

Source: [`src/legal/wide/words.mach`](../../../../src/legal/wide/words.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Work`](#work) | `rec` | a function being split |
| [`Flagged`](#flagged) | `rec` | a word and a flag, none where the flag is known not to be set |

| Functions | |
| :--- | :--- |
| [`fail`](#fail) | keep the first failure |
| [`finished`](#finished) | the end of one rewrite: ok, or its first failure, the builder's included |
| [`integer`](#integer) | the integer type of a width |
| [`fresh`](#fresh) | room for n words that live until the visit ends, n at most MOST |
| [`constant`](#constant) | the constant of an integer type holding x |
| [`small`](#small) | the word holding n |
| [`zero`](#zero) | the zero word |
| [`ones`](#ones) | the word whose every bit is one |
| [`zeros`](#zeros) | n zero words |
| [`is_zero`](#is_zero) | whether a value is a constant every bit of which is zero |
| [`words_of`](#words_of) | the words of a value already split, or of a constant, which are made here |
| [`split`](#split) | the n words of a constant |
| [`hold`](#hold) | record the words a value is split into |
| [`held`](#held) | the words a value was split into, empty when it was not |
| [`add`](#add) | the sum of two words, a zero operand answering the other |
| [`sub`](#sub) | the difference of two words, a zero subtrahend answering the first |
| [`mul`](#mul) | the low word of the product of two words, a zero operand answering itself |
| [`and_`](#and_) | the bitwise and of two words, a zero operand answering itself |
| [`or_`](#or_) | the bitwise or of two words, a zero operand answering the other |
| [`xor_`](#xor_) | the bitwise xor of two words, a zero operand answering the other |
| [`not_`](#not_) | the bitwise complement of a word |
| [`shift`](#shift) | a shift of a word by a count in a word, by the ir's rule for a count of the width or more |
| [`shift_by`](#shift_by) | a shift of a word by a constant count below the width |
| [`fill`](#fill) | every bit of a word its sign bit |
| [`widen`](#widen) | a condition as a word, 0 or 1 |
| [`test`](#test) | a condition: whether two words compare as an opcode compares them |
| [`none_set`](#none_set) | whether a word is zero |
| [`pick`](#pick) | then where a condition holds, else otherwise |
| [`either`](#either) | either of two conditions, none standing for one known not to hold |
| [`plus`](#plus) | the sum of two words and the carry out of it |
| [`minus`](#minus) | the difference of two words and the borrow out of it |
| [`joined`](#joined) | the sum or the difference of two integers of two words each, in one operation |
| [`carried`](#carried) | the sum of two words and a carry in, and the carry out |
| [`borrowed`](#borrowed) | the difference of two words less a borrow in, and the borrow out |
| [`plus_carry`](#plus_carry) | a word plus a carry, the carry out not wanted |
| [`high`](#high) | the high word of the product of two words read as unsigned |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST` | `usize` | `128` | the most words a value is split into, a product's full width included: a 512 bit integer's product over words of 8 bits |

## Types

### Work

```mach
pub rec Work {
    site:   Site;
    word:   u32;
    paired: bool;
    wty:    Type;
    bit:    Type;
    keep:   *std.allocator.Allocator;
    words:  std.collections.vector.Vector[Slice[Value]];
    zero:   opt[Value];
    failed: opt[mirl.pass.refusal.Error];
    stand:  [128]Value;
}
```

a function being split

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | where its instructions are made, the scratch storage one rewrite's constants are read in |
| `word` | `u32` | the bits of one word |
| `paired` | `bool` | the target sums and subtracts two words with the carry between them in its flags |
| `wty` | `Type` | the integer type of one word |
| `bit` | `Type` | the condition type |
| `keep` | `*std.allocator.Allocator` | storage the words of every value live in until the visit ends |
| `words` | `std.collections.vector.Vector[Slice[Value]]` | the words of each value split so far, by its index, empty for one not split |
| `zero` | `opt[Value]` | the constant zero word, once made |
| `failed` | `opt[mirl.pass.refusal.Error]` | the first failure |
| `stand` | `[128]Value` | the words a failed call answers |

### Flagged

```mach
pub rec Flagged {
    value: Value;
    flag:  opt[Value];
}
```

a word and a flag, none where the flag is known not to be set

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the word |
| `flag` | `opt[Value]` | the flag |

## Functions

### fail

```mach
pub fun fail(w: *Work, why: mirl.pass.refusal.Error)
```

keep the first failure

### finished

```mach
pub fun finished(w: *Work) err[mirl.pass.refusal.Error]
```

the end of one rewrite: ok, or its first failure, the builder's included

### integer

```mach
pub fun integer(w: *Work, width: u32) Type
```

the integer type of a width

### fresh

```mach
pub fun fresh(w: *Work, n: usize) Slice[Value]
```

room for n words that live until the visit ends, n at most MOST

### constant

```mach
pub fun constant(w: *Work, ty: Type, x: Wide) Value
```

the constant of an integer type holding x

### small

```mach
pub fun small(w: *Work, n: u64) Value
```

the word holding n

### zero

```mach
pub fun zero(w: *Work) Value
```

the zero word

### ones

```mach
pub fun ones(w: *Work) Value
```

the word whose every bit is one

### zeros

```mach
pub fun zeros(w: *Work, n: usize) Slice[Value]
```

n zero words

### is_zero

```mach
pub fun is_zero(w: *Work, v: Value) bool
```

whether a value is a constant every bit of which is zero

### words_of

```mach
pub fun words_of(w: *Work, v: Value, n: usize) Slice[Value]
```

the words of a value already split, or of a constant, which are made here

### split

```mach
pub fun split(w: *Work, x: Wide, n: usize) Slice[Value]
```

the n words of a constant

### hold

```mach
pub fun hold(w: *Work, v: Value, words: Slice[Value])
```

record the words a value is split into

### held

```mach
pub fun held(w: *Work, v: Value) Slice[Value]
```

the words a value was split into, empty when it was not

### add

```mach
pub fun add(w: *Work, a: Value, b: Value) Value
```

the sum of two words, a zero operand answering the other

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the first word |
| `b` | the second word |
| **returns** | the sum, wrapping at the word width, or a stand-in after a failure |

### sub

```mach
pub fun sub(w: *Work, a: Value, b: Value) Value
```

the difference of two words, a zero subtrahend answering the first

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the word subtracted from |
| `b` | the word subtracted |
| **returns** | a less b, wrapping at the word width, or a stand-in after a failure |

### mul

```mach
pub fun mul(w: *Work, a: Value, b: Value) Value
```

the low word of the product of two words, a zero operand answering itself

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the first word |
| `b` | the second word |
| **returns** | the product's low word, or a stand-in after a failure |

### and_

```mach
pub fun and_(w: *Work, a: Value, b: Value) Value
```

the bitwise and of two words, a zero operand answering itself

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the first word |
| `b` | the second word |
| **returns** | the and of both, or a stand-in after a failure |

### or_

```mach
pub fun or_(w: *Work, a: Value, b: Value) Value
```

the bitwise or of two words, a zero operand answering the other

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the first word |
| `b` | the second word |
| **returns** | the or of both, or a stand-in after a failure |

### xor_

```mach
pub fun xor_(w: *Work, a: Value, b: Value) Value
```

the bitwise xor of two words, a zero operand answering the other

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the first word |
| `b` | the second word |
| **returns** | the xor of both, or a stand-in after a failure |

### not_

```mach
pub fun not_(w: *Work, a: Value) Value
```

the bitwise complement of a word

| Parameter | |
| :--- | :--- |
| `w` | the function being split |
| `a` | the word |
| **returns** | every bit of a flipped, or a stand-in after a failure |

### shift

```mach
pub fun shift(w: *Work, code: Opcode, a: Value, count: Value) Value
```

a shift of a word by a count in a word, by the ir's rule for a count of the
width or more

### shift_by

```mach
pub fun shift_by(w: *Work, code: Opcode, a: Value, count: u32) Value
```

a shift of a word by a constant count below the width

### fill

```mach
pub fun fill(w: *Work, a: Value) Value
```

every bit of a word its sign bit

### widen

```mach
pub fun widen(w: *Work, c: Value) Value
```

a condition as a word, 0 or 1

### test

```mach
pub fun test(w: *Work, code: Opcode, a: Value, b: Value) Value
```

a condition: whether two words compare as an opcode compares them

### none_set

```mach
pub fun none_set(w: *Work, a: Value) Value
```

whether a word is zero

### pick

```mach
pub fun pick(w: *Work, c: Value, then: Value, otherwise: Value) Value
```

then where a condition holds, else otherwise

### either

```mach
pub fun either(w: *Work, a: opt[Value], b: opt[Value]) opt[Value]
```

either of two conditions, none standing for one known not to hold

### plus

```mach
pub fun plus(w: *Work, a: Value, b: Value) Flagged
```

the sum of two words and the carry out of it

### minus

```mach
pub fun minus(w: *Work, a: Value, b: Value) Flagged
```

the difference of two words and the borrow out of it

### joined

```mach
pub fun joined(w: *Work, code: Opcode, a: Slice[Value], b: Slice[Value]) Slice[Value]
```

the sum or the difference of two integers of two words each, in one operation

| Parameter | |
| :--- | :--- |
| `w` | the split |
| `code` | `add.words` or `sub.words` |
| `a` | the words of the first, low word first |
| `b` | the words of the second |
| **returns** | the words it gives |

### carried

```mach
pub fun carried(w: *Work, a: Value, b: Value, carry: opt[Value]) Flagged
```

the sum of two words and a carry in, and the carry out

### borrowed

```mach
pub fun borrowed(w: *Work, a: Value, b: Value, borrow: opt[Value]) Flagged
```

the difference of two words less a borrow in, and the borrow out

### plus_carry

```mach
pub fun plus_carry(w: *Work, a: Value, carry: opt[Value]) Value
```

a word plus a carry, the carry out not wanted

### high

```mach
pub fun high(w: *Work, a: Value, b: Value) Value
```

the high word of the product of two words read as unsigned

