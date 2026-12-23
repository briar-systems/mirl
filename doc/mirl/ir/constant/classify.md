[mirl](../../README.md) / [ir](../README.md) / [constant](README.md) / **classify**

# mirl.ir.constant.classify

whether constants of a module are equal, zero, or the consumer's to set

a constant is asked by its id and answered through its elements at any
depth, so each question takes the module that holds them.

Source: [`src/ir/constant/classify.mach`](../../../../src/ir/constant/classify.mach)

Uses types from [`mirl.ir.module`](../module.md).

| Functions | |
| :--- | :--- |
| [`all_zero`](#all_zero) | whether every bit of a constant of a module is zero: a zero, a number whose bits are zero, a run of zero bytes, or an aggregate of such constants |
| [`same_constant`](#same_constant) | whether two constants of a module hold one value: one number or zero by its bits, whatever its type, or one aggregate, address, absolute address, specialization or run of bytes |
| [`specialized`](#specialized) | whether a constant's value is its consumer's to set: a specialization constant, or an aggregate that holds one at any depth |
| [`specialization`](#specialization) | the first specialization constant of an id, none when the module has none |

---

## Functions

### all_zero

```mach
pub fun all_zero(m: *Module, c: Constant) bool
```

whether every bit of a constant of a module is zero: a zero, a number whose bits are zero, a run of zero bytes, or an
aggregate of such constants. an address, an absolute address and a specialization constant are not, nor an id the
module has no constant for

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `c` | the constant |
| **returns** | whether every bit of it is zero |

### same_constant

```mach
pub fun same_constant(m: *Module, x: Constant, y: Constant) res[bool, mirl.ir.module.Error]
```

whether two constants of a module hold one value: one number or zero by its bits, whatever its type, or one
aggregate, address, absolute address, specialization or run of bytes

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `x` | one constant |
| `y` | the other |
| **returns** | whether they are the same, or the id the module has no constant for |

### specialized

```mach
pub fun specialized(m: *Module, c: Constant) bool
```

whether a constant's value is its consumer's to set: a specialization
constant, or an aggregate that holds one at any depth

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `c` | the constant |
| **returns** | whether it is, false for an id the module has no constant for |

### specialization

```mach
pub fun specialization(m: *Module, id: u32) opt[Constant]
```

the first specialization constant of an id, none when the module has none

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `id` | the specialization id |
| **returns** | the constant, or none |

