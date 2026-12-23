[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **constant**

# mirl.target.spirv.constant

the constants a function's values are made of: the bits of one, the
constant instruction of the module a value made of constants alone is, and
what a stack slot holds where a call reads it as a constant

Source: [`src/target/spirv/constant.mach`](../../../../src/target/spirv/constant.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Fixed`](#fixed) | `rec` | a constant instruction of the module |

| Functions | |
| :--- | :--- |
| [`constant_bits`](#constant_bits) | the bits of an integer constant value, none for any other value |
| [`fixed`](#fixed-1) | the constant a value is where it is made of constants alone, a constant, an operation over specialization constants the module states as one, a vector built or splat of constants or a load of one, none for any other value |
| [`nonzero`](#nonzero) | the bits of the first component of the constant `v` that is not zero, none where every component is zero, read through the shapes `fixed` makes a constant of |
| [`slot_constant`](#slot_constant) | the constant a call reads from the stack slot `slot` at instruction `at`, none where what the slot holds there is no constant: the slot written whole, by a copy of a module-scope `val`, of another slot that holds a constant or by a fill of zero, and then any of its elements stored a constant, every write in the call's own block ahead of it, as an aggregate literal or a copy of a `val` passed whole is written |

---

## Types

### Fixed

```mach
pub rec Fixed {
    id:      u32;
    special: bool;
}
```

a constant instruction of the module

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | its id |
| `special` | `bool` | whether it is a specialization constant, or a composite holding one |

## Functions

### constant_bits

```mach
pub fun constant_bits(e: *Emitter, v: Value) opt[u64]
```

the bits of an integer constant value, none for any other value

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | the bits, the low word of a wider integer |

### fixed

```mach
pub fun fixed(e: *Emitter, v: Value) opt[Fixed]
```

the constant a value is where it is made of constants alone, a constant, an operation over specialization constants
the module states as one, a vector built or splat of constants or a load of one, none for any other value

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the value |
| **returns** | the constant, none for any other value |

### nonzero

```mach
pub fun nonzero(e: *Emitter, v: Value) opt[u64]
```

the bits of the first component of the constant `v` that is not zero, none where every component is zero, read
through the shapes `fixed` makes a constant of

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `v` | the constant value |
| **returns** | the bits, none where every component is zero |

### slot_constant

```mach
pub fun slot_constant(e: *Emitter, slot: Value, at: Instruction, depth: u32) opt[Fixed]
```

the constant a call reads from the stack slot `slot` at instruction `at`,
none where what the slot holds there is no constant: the slot written whole,
by a copy of a module-scope `val`, of another slot that holds a constant or
by a fill of zero, and then any of its elements stored a constant, every
write in the call's own block ahead of it, as an aggregate literal or a copy
of a `val` passed whole is written. a write the slot takes any other way, a
write a run-time value makes, or an element a whole copy of a `val` leaves
under a store, is no constant

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `slot` | the stack slot |
| `at` | the instruction that reads it |
| `depth` | how many copies were followed to reach the slot |
| **returns** | the constant, none where there is none |

