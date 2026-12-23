[mirl](../README.md) / [target](README.md) / **data**

# mirl.target.data

the image of a global's initial value: its bytes and the addresses in it

the bytes are laid out by the target's data layout in the architecture's
byte order, every bit the constant does not state zero. an address is a
datum the object relocates, at its offset and of its type's width, and
its bytes stay zero for the relocation to fill.

an image may be of a window of the value, the bytes of one range of it, as a
fold reads the bytes one load of a constant global takes: only the elements
of an array that reach the window are walked, so a window costs what the
constant's depth and the window's length do, whatever the value's size.

Source: [`src/target/data.mach`](../../../src/target/data.mach)

Uses types from [`mirl.ir.id`](../ir/id.md), [`mirl.ir.module`](../ir/module.md), [`mirl.target.record`](record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Datum`](#datum) | `rec` | an address in an image |
| [`Image`](#image) | `rec` | the image of one initial value, or of a window of it |
| [`Error`](#error) | `tag` | why an image was not made |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back an image's storage |
| [`image`](#image-1) | the image of a constant |
| [`window`](#window) | the image of the bytes `from` to `from + length` of a constant, which its type's size bounds |

---

## Types

### Datum

```mach
pub rec Datum {
    offset: u64;
    symbol: mirl.ir.id.Symbol;
    addend: i64;
    width:  u64;
    minus:  opt[mirl.ir.id.Symbol];
}
```

an address in an image

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | where it starts |
| `symbol` | `mirl.ir.id.Symbol` | the function or global it is the address of |
| `addend` | `i64` | added to that address |
| `width` | `u64` | its width in bytes |
| `minus` | `opt[mirl.ir.id.Symbol]` | the symbol whose address is taken away, for the distance between two symbols |

### Image

```mach
pub rec Image {
    from:   u64;
    bytes:  std.collections.vector.Vector[u8];
    datums: std.collections.vector.Vector[Datum];
}
```

the image of one initial value, or of a window of it

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u64` | the offset of its first byte in the value |
| `bytes` | `std.collections.vector.Vector[u8]` | its bytes from there, zero where an address is |
| `datums` | `std.collections.vector.Vector[Datum]` | the addresses that reach its bytes, by their offset in the value |

### Error

```mach
pub tag Error: u8 {
    alloc:  std.allocator.Error;
    layout: mirl.target.record.Error;
    ir:     mirl.ir.module.Error;
}
```

why an image was not made

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `layout` | `mirl.target.record.Error` | the data layout gives a part of it no extent |
| `ir` | `mirl.ir.module.Error` | the module refused a read of a constant or a type |

## Functions

### dnit

```mach
pub fun dnit(i: *Image)
```

give back an image's storage

### image

```mach
pub fun image(a: *std.allocator.Allocator, m: *Module, l: *Layout, space: u32, order: std.encoding.binary.Order, c: mirl.ir.id.Constant, size: u64) res[Image, Error]
```

the image of a constant

| Parameter | |
| :--- | :--- |
| `a` | the allocator the image takes, the caller's to release |
| `m` | the module the constant is of |
| `l` | the layout of the module's types for the target |
| `space` | the address space the constant is laid out in |
| `order` | the architecture's byte order |
| `c` | the constant |
| `size` | its type's size |
| **returns** | its image, or why it has none, leaving nothing |

### window

```mach
pub fun window(a: *std.allocator.Allocator, m: *Module, l: *Layout, space: u32, order: std.encoding.binary.Order, c: mirl.ir.id.Constant, from: u64, length: u64) res[Image, Error]
```

the image of the bytes `from` to `from + length` of a constant, which its type's size bounds

| Parameter | |
| :--- | :--- |
| `a` | the allocator the image takes, the caller's to release |
| `m` | the module the constant is of |
| `l` | the layout of the module's types for the target |
| `space` | the address space the constant is laid out in |
| `order` | the architecture's byte order |
| `c` | the constant |
| `from` | the window's first byte |
| `length` | its length in bytes |
| **returns** | its image, or why it has none, leaving nothing |

