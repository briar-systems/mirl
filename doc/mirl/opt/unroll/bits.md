[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **bits**

# mirl.opt.unroll.bits

what a copy of a loop knows of an integer's low bits, read from what it knows of the stepping parameter: the pair
form reads it to fix a trip's parity, the lane form to make an index a constant, through a table of constants the
index is read from too, and the saving of the full form to follow a trip through the branches it decides
(doc/analysis/unroll.md)

Source: [`src/opt/unroll/bits.mach`](../../../../src/opt/unroll/bits.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Known`](#known) | `rec` | what is known of an integer in one copy of a loop: its low `bits` bits, which hold `x`, all of it where `bits` reaches its width |

| Functions | |
| :--- | :--- |
| [`clear_low`](#clear_low) | whether the low bits of a value are known clear: a constant whose are, a sum or difference of two such, a product or `and` with one such, or a left shift by at least that many |
| [`low`](#low) | what is known of an integer from its low bits |
| [`least`](#least) | the smaller of two counts of bits |
| [`whole`](#whole) | whether all of a value is known |
| [`known`](#known-1) | what is known of a value in a copy that knows the low bits of its stepping parameter, through at most `depth` operations: a constant whole, a sum, difference or product to the bits both operands are known by, a left shift by a known count to that many more, a mask or an unsigned remainder by a power of two whole where the masked bits are known, a widening or narrowing as its operand, and a load of a fixed global whole where its index is (`tabled`), so it may be known in one copy and not in another whose index lies outside the global |
| [`decided`](#decided) | whether a compare of two integers holds in a copy that knows the low bits of its stepping parameter |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEPTH` | `u32` | `8` | how deep the walk for clear low bits goes |
| `REACH` | `u32` | `8` | how deep the walk of an index goes |

## Types

### Known

```mach
pub rec Known {
    bits: u32;
    x:    u64;
}
```

what is known of an integer in one copy of a loop: its low `bits` bits, which hold `x`, all of it where `bits`
reaches its width

| Field | Type | |
| :--- | :--- | :--- |
| `bits` | `u32` | how many low bits are known |
| `x` | `u64` | those bits, every bit above them clear |

## Functions

### clear_low

```mach
pub fun clear_low(x: *mirl.transform.region.Run, v: Value, bits: u64, depth: u32) bool
```

whether the low bits of a value are known clear: a constant whose are, a sum or difference of two such, a product or
`and` with one such, or a left shift by at least that many

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `v` | the value |
| `bits` | how many low bits |
| `depth` | how many more operations the walk follows |
| **returns** | whether they are known clear, false where the walk cannot tell |

### low

```mach
pub fun low(bits: u32, x: u64) Known
```

what is known of an integer from its low bits

| Parameter | |
| :--- | :--- |
| `bits` | how many low bits are known, 64 at most |
| `x` | a number whose low `bits` bits they are |
| **returns** | those bits of `x` known, the bits above them clear |

### least

```mach
pub fun least(a: u32, b: u32) u32
```

the smaller of two counts of bits

| Parameter | |
| :--- | :--- |
| `a` | one count |
| `b` | the other |
| **returns** | the smaller |

### whole

```mach
pub fun whole(k: Known, width: u32) bool
```

whether all of a value is known

| Parameter | |
| :--- | :--- |
| `k` | what is known of it |
| `width` | its bits |
| **returns** | whether every one of them is known |

### known

```mach
pub fun known(x: *mirl.transform.region.Run, v: Value, p: Value, at: Known, depth: u32) res[Known, mirl.pass.refusal.Error]
```

what is known of a value in a copy that knows the low bits of its stepping parameter, through at most `depth`
operations: a constant whole, a sum, difference or product to the bits both operands are known by, a left shift by a
known count to that many more, a mask or an unsigned remainder by a power of two whole where the masked bits are
known, a widening or narrowing as its operand, and a load of a fixed global whole where its index is (`tabled`), so it
may be known in one copy and not in another whose index lies outside the global

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `v` | the value |
| `p` | the loop's stepping parameter |
| `at` | what the copy knows of `p` |
| `depth` | how many more operations the walk follows |
| **returns** | what is known of `v` there, no bits of a value that is no integer or the walk cannot follow, or why a read of a fixed global failed |

### decided

```mach
pub fun decided(x: *mirl.transform.region.Run, v: Value, p: Value, at: Known) res[opt[bool], mirl.pass.refusal.Error]
```

whether a compare of two integers holds in a copy that knows the low bits of its stepping parameter

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `v` | the condition |
| `p` | the loop's stepping parameter |
| `at` | what the copy knows of `p` |
| **returns** | whether it does, none where `v` is no compare of integers the copy knows whole (`known`), or why a read of a fixed global failed |

