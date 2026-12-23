[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **signature**

# mirl.target.wasm.signature

the wasm function type of an ir signature, read from its placement

the basic c abi places every piece as an operand of wasm's call, numbered
from the first param, so a function's params and results are its pieces in
operand order, each the value type its piece is held in: the address of a
copy for a value by reference, the value's own type for a scalar a piece
carries whole, and the integer of a piece's bytes otherwise, as the abi
legalisation types every piece. a declaration, a definition and a direct
call all read their type here, so they agree by construction.

Source: [`src/target/wasm/signature.mach`](../../../../src/target/wasm/signature.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Signature`](#signature) | `rec` | a function type's params and results, by their value type codes |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty signature |
| [`dnit`](#dnit) | give back a signature's storage |
| [`of`](#of) | the wasm function type of a signature under the build's convention rows |

---

## Types

### Signature

```mach
pub rec Signature {
    params:  std.collections.vector.Vector[u32];
    results: std.collections.vector.Vector[u32];
}
```

a function type's params and results, by their value type codes

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Signature
```

an empty signature

### dnit

```mach
pub fun dnit(s: *Signature)
```

give back a signature's storage

### of

```mach
pub fun of(a: *std.allocator.Allocator, b: *Build, l: *Layout, signature: Type, pointer: u32, out: *Signature) err[Error]
```

the wasm function type of a signature under the build's convention rows

| Parameter | |
| :--- | :--- |
| `a` | the allocator the placement takes |
| `b` | the build |
| `l` | the layout of the module's types |
| `signature` | the function type |
| `pointer` | the value type of an address |
| `out` | an empty signature, filled |
| **returns** | ok, or why not: a type the table or layout refused, storage refused, the signature not placed, or a piece of no value type |

