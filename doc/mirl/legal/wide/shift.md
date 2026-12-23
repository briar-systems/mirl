[mirl](../../README.md) / [legal](../README.md) / [wide](README.md) / **shift**

# mirl.legal.wide.shift

the shifts of wide integers over their words

a value is read as its words with zeros below them and, above them, zeros
or the fill of its sign, and a shift by k moves it k / W words and then
k % W bits, each word taking the bits that cross into it from its neighbour.
a constant count is applied as it stands. a count in a value moves the words
by each bit of k / W in turn, choosing each word with a select, then shifts
the bits by k % W, the bits crossing in by the width less it, which the ir
gives as zero where k % W is zero. a count of the width or more gives every
word zero or the fill, by the ir's rule, chosen with a select. nothing
branches, so the time a shift takes does not depend on its count.

Source: [`src/legal/wide/shift.mach`](../../../../src/legal/wide/shift.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Way`](#way) | `tag` | which way a shift moves the bits and what it fills with |

| Functions | |
| :--- | :--- |
| [`by_constant`](#by_constant) | a shifted by a constant count below its width |
| [`by_value`](#by_value) | a shifted by a count of as many words, by the ir's rule for a count of the width or more |

---

## Types

### Way

```mach
pub tag Way: u8 {
    left;
    zero;
    sign;
}
```

which way a shift moves the bits and what it fills with

| Case | Payload | |
| :--- | :--- | :--- |
| `left` |  | toward the top, filling with zeros |
| `zero` |  | toward the bottom, filling with zeros |
| `sign` |  | toward the bottom, filling with the sign bit |

## Functions

### by_constant

```mach
pub fun by_constant(w: *Work, way: Way, a: Slice[Value], k: u32) Slice[Value]
```

a shifted by a constant count below its width

### by_value

```mach
pub fun by_value(w: *Work, way: Way, a: Slice[Value], c: Slice[Value]) Slice[Value]
```

a shifted by a count of as many words, by the ir's rule for a count of the
width or more

