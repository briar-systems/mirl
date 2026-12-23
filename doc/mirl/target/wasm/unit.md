[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **unit**

# mirl.target.wasm.unit

what the code of every function of a module is emitted against

the module is laid out before any body: each function's index and its
type, each global's address in the object's own layout, and the global
that holds the stack pointer. a body reads them and changes none, naming
each of them by its symbol, its index or address the provisional value its
site holds.

Source: [`src/target/wasm/unit.mach`](../../../../src/target/wasm/unit.mach)

Uses types from [`mirl.target.wasm.line`](line.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unit`](#unit) | `rec` |  |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SYMBOL` | `u32` | `0xFFFFFFFF` | a module laid out for its bodies |

## Types

### Unit

```mach
pub rec Unit {
    a:          *std.allocator.Allocator;
    m:          *Module;
    b:          *Build;
    t:          *Target;
    l:          *Layout;
    cache:      *Cache;
    pointer:    u32;
    bytes:      u64;
    codec:      *masc.core.dispatch.Codec;
    ctx:        *masc.core.state.Context;
    index:      std.collections.vector.Vector[u32];
    named:      std.collections.vector.Vector[u32];
    held:       std.collections.vector.Vector[Function];
    types:      std.collections.vector.Vector[u32];
    signatures: std.collections.vector.Vector[Signature];
    addresses:  std.collections.vector.Vector[u64];
    stack:      u32;
    threadless: bool;
    warnings:   *std.collections.vector.Vector[Warning];
    lines:      std.collections.vector.Vector[mirl.target.wasm.line.Body];
    stated:     bool;
    heads:      Heads;
    features:   Features;
}
```

