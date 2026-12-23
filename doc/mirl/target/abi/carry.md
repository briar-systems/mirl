[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **carry**

# mirl.target.abi.carry

the integer a vector of conditions crosses a boundary as

a unit that keeps its masks in a register file of their own (`capability.MaskPlace.file`) holds a vector of
conditions as one bit a lane, and a psabi passes such a mask as an integer of those bits, as x86-64's passes an
avx-512 opmask as an `__mmask8` to `__mmask64`. where the build holds a vector of conditions whole on such a unit, the
vector crosses a call, an entry and a return as the integer of its bits, lane 0 lowest, in the narrowest of 8, 16,
32 and 64 bits with room for its lanes, zero extended. the build's units decide it and no function's, so every
caller and callee of a signature under one build agree. a signature is classified as its carried form (`carried`),
and the abi legalisation makes each such value its carrier where it travels out and rebuilds it where it arrives

Source: [`src/target/abi/carry.mach`](../../../../src/target/abi/carry.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.target.vector`](../vector.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a type's carrier could not be read |

| Functions | |
| :--- | :--- |
| [`carrier`](#carrier) | the integer a value of a type crosses a boundary as in its place |
| [`carried`](#carried) | a signature as it is classified: each parameter and result that has a carrier as that carrier, zero extended, and the signature itself where none has |

---

## Types

### Error

```mach
pub tag Error: u8 {
    types: mirl.ir.type.table.Error;
    alloc: std.allocator.Error;
    units: mirl.target.vector.Error;
}
```

why a type's carrier could not be read

| Case | Payload | |
| :--- | :--- | :--- |
| `types` | `mirl.ir.type.table.Error` | a type could not be read or made |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `units` | `mirl.target.vector.Error` | the build's vector units could not be read |

## Functions

### carrier

```mach
pub fun carrier(l: *Layout, ty: Type) res[opt[Type], Error]
```

the integer a value of a type crosses a boundary as in its place

| Parameter | |
| :--- | :--- |
| `l` | the layout of the module the type is in, under the build |
| `ty` | the type |
| **returns** | the integer, none where it crosses as itself, or why the type or the units could not be read |

### carried

```mach
pub fun carried(a: *std.allocator.Allocator, l: *Layout, signature: Type) res[Type, Error]
```

a signature as it is classified: each parameter and result that has a carrier as that carrier, zero extended, and
the signature itself where none has

| Parameter | |
| :--- | :--- |
| `a` | the allocator the lists take while the signature is made |
| `l` | the layout of the module the signature is in, under the build |
| `signature` | the function type |
| **returns** | the function type classified, or why a type or the units could not be read |

