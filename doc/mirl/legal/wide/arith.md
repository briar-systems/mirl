[mirl](../../README.md) / [legal](../README.md) / [wide](README.md) / **arith**

# mirl.legal.wide.arith

the arithmetic of wide integers over their words, one algorithm for every
width and every word width

a sum carries from each word into the next and a difference borrows, the top
word's carry or borrow made only where an overflow flag asks for it. a
product is the sum of the products of every pair of words, each the low and
the high word of a word product, added in one row of words per word of the
first operand. a comparison decides on the most significant word and falls
to the words below it only where those are equal, reading the top word as
its opcode reads it and every other word as unsigned. the counts count word
by word and carry the count of the words they pass over, held in as many
words as the count of the whole width needs.

Source: [`src/legal/wide/arith.mach`](../../../../src/legal/wide/arith.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Logic`](#logic) | `tag` | a bitwise operation of two operands |
| [`Compare`](#compare) | `rec` | how a comparison is made of word comparisons |

| Functions | |
| :--- | :--- |
| [`sum`](#sum) | the sum of two values of as many words, and the carry out of the top word where carry is not nil |
| [`difference`](#difference) | the difference of two values of as many words, and the borrow out of the top word where borrow is not nil |
| [`negate`](#negate) | the two's complement negation |
| [`bitwise`](#bitwise) | a bitwise operation, word by word |
| [`each`](#each) | an operation of one operand applied to each word |
| [`product`](#product) | the low columns words of the product of two values of as many words: every column for the low half, twice as many for the whole product |
| [`compare`](#compare-1) | a comparison of two values of as many words, a condition |
| [`select`](#select) | then where a condition holds, else otherwise, word by word |
| [`extend`](#extend) | the words of a value extended to n words, its own words first and every word above them zero or the fill of its sign |
| [`extend_narrow`](#extend_narrow) | the words of a value narrower than a word, extended to n words |
| [`low`](#low) | the low n words of a value |
| [`truncate`](#truncate) | a value narrower than a word or a word, from the low word of a wide one |
| [`population`](#population) | the number of one bits of a value of n words, as n words |
| [`leading`](#leading) | the number of zero bits above the highest one bit of a value of n words, its width when it is zero, as n words: the count of each word, past every zero word above the lowest |
| [`trailing`](#trailing) | the number of zero bits below the lowest one bit of a value of n words, its width when it is zero, as n words |
| [`swap`](#swap) | the bytes of a value of n words in reverse order: its words in reverse order, each with its bytes reversed |
| [`any`](#any) | whether any word of a value is not zero |
| [`signed_overflow`](#signed_overflow) | whether a sum or difference of values read as signed overflows: its top word has the sign the operands' top words do not give it |
| [`high`](#high) | the high n words of the exact product of two values of n words, each read as signed or unsigned as the reading says |
| [`checked_product`](#checked_product) | the product of two values of n words, its low n words, and whether the whole product does not fit in n words read as signed or unsigned |

---

## Types

### Logic

```mach
pub tag Logic: u8 {
    both;
    either;
    differ;
}
```

a bitwise operation of two operands

| Case | Payload | |
| :--- | :--- | :--- |
| `both` |  | the and |
| `either` |  | the or |
| `differ` |  | the exclusive or |

### Compare

```mach
pub rec Compare {
    code:      Opcode;
    low:       Opcode;
    symmetric: bool;
}
```

how a comparison is made of word comparisons

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `Opcode` | the comparison's own opcode, which decides on the top word |
| `low` | `Opcode` | the unsigned comparison of the same relation, for every word below |
| `symmetric` | `bool` | the relation holds of equal words alone or of unequal words alone, so it reads whether every word is equal |

## Functions

### sum

```mach
pub fun sum(w: *Work, a: Slice[Value], b: Slice[Value], carry: *opt[Value]) Slice[Value]
```

the sum of two values of as many words, and the carry out of the top word
where carry is not nil

### difference

```mach
pub fun difference(w: *Work, a: Slice[Value], b: Slice[Value], borrow: *opt[Value]) Slice[Value]
```

the difference of two values of as many words, and the borrow out of the top
word where borrow is not nil

### negate

```mach
pub fun negate(w: *Work, a: Slice[Value]) Slice[Value]
```

the two's complement negation

### bitwise

```mach
pub fun bitwise(w: *Work, how: Logic, a: Slice[Value], b: Slice[Value]) Slice[Value]
```

a bitwise operation, word by word

### each

```mach
pub fun each(w: *Work, code: Opcode, a: Slice[Value]) Slice[Value]
```

an operation of one operand applied to each word

### product

```mach
pub fun product(w: *Work, a: Slice[Value], b: Slice[Value], columns: usize) Slice[Value]
```

the low columns words of the product of two values of as many words: every
column for the low half, twice as many for the whole product

### compare

```mach
pub fun compare(w: *Work, how: Compare, a: Slice[Value], b: Slice[Value]) Value
```

a comparison of two values of as many words, a condition

### select

```mach
pub fun select(w: *Work, c: Value, then: Slice[Value], otherwise: Slice[Value]) Slice[Value]
```

then where a condition holds, else otherwise, word by word

### extend

```mach
pub fun extend(w: *Work, a: Slice[Value], n: usize, signed: bool) Slice[Value]
```

the words of a value extended to n words, its own words first and every
word above them zero or the fill of its sign

### extend_narrow

```mach
pub fun extend_narrow(w: *Work, x: Value, width: u32, n: usize, signed: bool) Slice[Value]
```

the words of a value narrower than a word, extended to n words

### low

```mach
pub fun low(w: *Work, a: Slice[Value], n: usize) Slice[Value]
```

the low n words of a value

### truncate

```mach
pub fun truncate(w: *Work, a: Slice[Value], to: Type, width: u32) Value
```

a value narrower than a word or a word, from the low word of a wide one

### population

```mach
pub fun population(w: *Work, a: Slice[Value]) Slice[Value]
```

the number of one bits of a value of n words, as n words

### leading

```mach
pub fun leading(w: *Work, a: Slice[Value]) Slice[Value]
```

the number of zero bits above the highest one bit of a value of n words, its
width when it is zero, as n words: the count of each word, past every zero
word above the lowest

### trailing

```mach
pub fun trailing(w: *Work, a: Slice[Value]) Slice[Value]
```

the number of zero bits below the lowest one bit of a value of n words, its
width when it is zero, as n words

### swap

```mach
pub fun swap(w: *Work, a: Slice[Value]) Slice[Value]
```

the bytes of a value of n words in reverse order: its words in reverse
order, each with its bytes reversed

### any

```mach
pub fun any(w: *Work, a: Slice[Value]) Value
```

whether any word of a value is not zero

### signed_overflow

```mach
pub fun signed_overflow(w: *Work, a: Value, b: Value, r: Value, difference: bool) Value
```

whether a sum or difference of values read as signed overflows: its top word
has the sign the operands' top words do not give it. for a sum the operands
agree in sign and the result does not, and for a difference they disagree
and the result has the second's sign

### high

```mach
pub fun high(w: *Work, a: Slice[Value], b: Slice[Value], how: Reading) Slice[Value]
```

the high n words of the exact product of two values of n words, each read as
signed or unsigned as the reading says

### checked_product

```mach
pub fun checked_product(w: *Work, a: Slice[Value], b: Slice[Value], signed: bool, overflow: *Value) Slice[Value]
```

the product of two values of n words, its low n words, and whether the
whole product does not fit in n words read as signed or unsigned

