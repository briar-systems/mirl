[mirl](../README.md) / [transform](README.md) / **demand**

# mirl.transform.demand

the bits of an operand a reader's result takes, given the bits taken of that result

every value here is a scalar integer of at most 64 bits and a set of its bits a mask, the lowest bit first. `trunc`
and `ext.u` take of their operand the bits of the narrower type taken of the result, and `ext.s` its top bit too
where a bit it makes is, `and` with a constant takes the result's bits within the constant, `or` with a constant
those outside it, `xor` and `not` the result's bits, a left shift by a constant the result's bits shifted right and
a logical right shift by a constant those shifted left, and `add`, `sub`, `mul` and `neg` every bit up to the
highest taken of the result, since a carry only moves up. every other reader takes every bit of every operand, so a
store, a call, a compare, a branch, a return, a shift's count and an operation not named here each read the whole
value, as does a kept or volatile one.

Source: [`src/transform/demand.mach`](../../../src/transform/demand.mach)

| Functions | |
| :--- | :--- |
| [`ones`](#ones) | the bits of a value of `width` bits, every one of the mask's from 64 up |
| [`plain`](#plain) | whether an instruction is plain: not volatile or kept |
| [`of_operand`](#of_operand) | the bits instruction `d` takes of its operand at place `k` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WHOLE` | `u64` | `0xffff_ffff_ffff_ffff` | every bit of a value of any width |

## Functions

### ones

```mach
pub fun ones(width: u32) u64
```

the bits of a value of `width` bits, every one of the mask's from 64 up

### plain

```mach
pub fun plain(d: *InstructionData) bool
```

whether an instruction is plain: not volatile or kept

### of_operand

```mach
pub fun of_operand(m: *Module, b: *Body, d: *InstructionData, k: usize, taken: u64) u64
```

the bits instruction `d` takes of its operand at place `k`

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body the instruction is of |
| `d` | the instruction |
| `k` | the operand |
| `taken` | the bits taken of its result, those past its width left out |
| **returns** | the bits, which may name some past the operand's width |

