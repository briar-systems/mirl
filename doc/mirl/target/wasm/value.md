[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **value**

# mirl.target.wasm.value

the wasm value type of an ir type

an integer of at most 32 bits is an i32, a narrower one held zero
extended so every bit above its width is clear, a 64-bit integer an i64,
a pointer the index type of the memory, binary32 and binary64 f32 and f64,
and a vector of 16 bytes whose lanes simd128 packs a v128, which the vector
legalisation leaves whole under simd128 alone. a pair of binary32 lanes is a
v128 holding them in its low half, its high half unspecified. a comparison's mask of as many
lanes as a v128 holds integers of a width simd128 packs is a v128 too, each
lane all ones or zeros at that width, as simd128's comparisons give it and
the vector legalisation leaves it to its sign extension under widened masks.
no other type is a value of wasm's own.

Source: [`src/target/wasm/value.mach`](../../../../src/target/wasm/value.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md).

| Functions | |
| :--- | :--- |
| [`of`](#of) | the value type of a type, none for one wasm holds no value of |
| [`vector_held`](#vector_held) | whether a vector is a v128: 16 bytes of lanes simd128 packs, or a pair of binary32 lanes in its low half |
| [`vector_bits`](#vector_bits) | the bits the lanes of a vector a v128 holds take, 0 for any other type and for a comparison's mask |
| [`mask_held`](#mask_held) | whether a comparison's mask of this many lanes is a v128: as many lanes as a v128 holds integers of 8, 16, 32 or 64 bits |
| [`lane_bits`](#lane_bits) | the bits of a lane simd128 packs, an integer of 8 to 64 bits or binary32 or binary64, 0 for any other |
| [`class`](#class) | the class of a value type, the column of the selection table |
| [`width`](#width) | the width of an integer type, 0 for any other |
| [`pointer`](#pointer) | the memory's index type for a pointer of `bytes` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `I32` | `u32` | `0x7F` |  |
| `I64` | `u32` | `0x7E` |  |
| `F32` | `u32` | `0x7D` |  |
| `F64` | `u32` | `0x7C` |  |
| `V128` | `u32` | `0x7B` | simd128's vector type, which a 16-byte vector travels a call as |

## Functions

### of

```mach
pub fun of(t: *mirl.ir.type.table.Table, ty: Type, pointer: u32) opt[u32]
```

the value type of a type, none for one wasm holds no value of

| Parameter | |
| :--- | :--- |
| `t` | the module's type table |
| `ty` | the type |
| `pointer` | the value type of the memory's index type |

### vector_held

```mach
pub fun vector_held(bits: u32, lanes: u32, float: bool) bool
```

whether a vector is a v128: 16 bytes of lanes simd128 packs, or a pair of
binary32 lanes in its low half

| Parameter | |
| :--- | :--- |
| `bits` | the bits of a lane |
| `lanes` | the lane count |
| `float` | whether a lane is a float |
| **returns** | whether it is |

### vector_bits

```mach
pub fun vector_bits(t: *mirl.ir.type.table.Table, ty: Type) u32
```

the bits the lanes of a vector a v128 holds take, 0 for any other type and
for a comparison's mask

### mask_held

```mach
pub fun mask_held(lanes: u32) bool
```

whether a comparison's mask of this many lanes is a v128: as many lanes as
a v128 holds integers of 8, 16, 32 or 64 bits

### lane_bits

```mach
pub fun lane_bits(t: *mirl.ir.type.table.Table, ty: Type) u32
```

the bits of a lane simd128 packs, an integer of 8 to 64 bits or binary32 or
binary64, 0 for any other

### class

```mach
pub fun class(code: u32) u32
```

the class of a value type, the column of the selection table

### width

```mach
pub fun width(t: *mirl.ir.type.table.Table, ty: Type) u32
```

the width of an integer type, 0 for any other

### pointer

```mach
pub fun pointer(bytes: u64) u32
```

the memory's index type for a pointer of `bytes`

