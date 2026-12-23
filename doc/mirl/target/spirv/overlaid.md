[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **overlaid**

# mirl.target.spirv.overlaid

the payloads of a tag in memory the host lays out, read and written as the
integers that memory holds them as

the host places every payload of a tag at one byte, and logical addressing
reads memory only at the types it is declared of, so a union that states
cases is declared there as integers narrow enough that each holds bytes of
one scalar alone (`mirl.target.layout.held`). a value of any payload is made
of the integers its scalars are whole numbers of, and is written as them, so
no byte of another part of memory is read or written with it.

a value of the union is a structure of every payload. one read makes each
payload of the same bytes, of which the program looks at the one the
discriminant names, and one written takes each integer from the payload the
discriminant beside it selects. a union that states cases is written only
with the structure that holds its discriminant, or as its one payload.

Source: [`src/target/spirv/overlaid.mach`](../../../../src/target/spirv/overlaid.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Words`](#words) | `rec` | the integers a union that states cases is held as |
| [`Source`](#source) | `rec` | where the integers of a union are read from |
| [`Discriminant`](#discriminant) | `rec` | a value that selects the payload of a tag, and its type |

| Functions | |
| :--- | :--- |
| [`words_of`](#words_of) | the integers a type that `mirl.target.layout.held` gave is, none for any other |
| [`size_of`](#size_of) | the bytes of a type as the host lays it out, 0 where it has no layout, which is refused |
| [`offset_of`](#offset_of) | the byte a member of a type is at as the host lays it out |
| [`stride_of`](#stride_of) | the bytes from one element of an array to the next as the host lays it out |
| [`chained`](#chained) | a pointer to the integer at a byte of a union's memory |
| [`read`](#read) | the value of a type a source holds at a byte, each part of it made of the integers that hold it |
| [`blank`](#blank) | the integers `bytes` bytes are written as, each NONE until a part of a value is written to it |
| [`write`](#write) | write a value of a type at a byte of the integers it is held as |
| [`tagged`](#tagged) | whether a type is a union that states cases |
| [`chosen`](#chosen) | write a value of a union that states cases at a byte of the integers it is held as, each integer that of the member whose case the discriminant is |

---

## Types

### Words

```mach
pub rec Words {
    word:  Type;
    bytes: u64;
    count: u64;
    array: bool;
}
```

the integers a union that states cases is held as

| Field | Type | |
| :--- | :--- | :--- |
| `word` | `Type` | the type of one |
| `bytes` | `u64` | the bytes of one, 1, 2, 4 or 8 |
| `count` | `u64` | how many there are, 1 where the union is held as one integer and no array |
| `array` | `bool` | whether they are an array |

### Source

```mach
pub rec Source {
    words:  Words;
    value:  u32;
    from:   Pointer;
    step:   u32;
    access: Slot;
}
```

where the integers of a union are read from

| Field | Type | |
| :--- | :--- | :--- |
| `words` | `Words` | the integers |
| `value` | `u32` | the id of a value of all of them, NONE where they are read from memory |
| `from` | `Pointer` | the pointer to them in memory |
| `step` | `u32` | the id of a number of integers known at run time that every byte is past, NONE for none |
| `access` | `Slot` | the memory operands each is read with |

### Discriminant

```mach
pub rec Discriminant {
    id:   u32;
    type: Type;
}
```

a value that selects the payload of a tag, and its type

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u32` | the value |
| `type` | `Type` | its type |

## Functions

### words_of

```mach
pub fun words_of(e: *Emitter, ty: Type) opt[Words]
```

the integers a type that `mirl.target.layout.held` gave is, none for any other

### size_of

```mach
pub fun size_of(e: *Emitter, ty: Type) u64
```

the bytes of a type as the host lays it out, 0 where it has no layout, which is refused

### offset_of

```mach
pub fun offset_of(e: *Emitter, ty: Type, member: u32) u64
```

the byte a member of a type is at as the host lays it out

### stride_of

```mach
pub fun stride_of(e: *Emitter, ty: Type) u64
```

the bytes from one element of an array to the next as the host lays it out

### chained

```mach
pub fun chained(e: *Emitter, p: Pointer, words: Words, step: u32, at: u64) Pointer
```

a pointer to the integer at a byte of a union's memory

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `p` | the pointer to the integers |
| `words` | the integers |
| `step` | the id of a number of integers known at run time the byte is past, NONE for none |
| `at` | the byte |
| **returns** | the pointer |

### read

```mach
pub fun read(e: *Emitter, s: *Source, ty: Type, at: u64) u32
```

the value of a type a source holds at a byte, each part of it made of the integers that hold it

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `s` | the source |
| `ty` | the type |
| `at` | the byte |
| **returns** | its id, NONE where the target holds no value of the type, which is refused |

### blank

```mach
pub fun blank(e: *Emitter, into: *std.collections.vector.Vector[u32], words: Words, bytes: u64) bool
```

the integers `bytes` bytes are written as, each NONE until a part of a value is written to it

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `into` | the integers, made |
| `words` | the type of each |
| `bytes` | the bytes |
| **returns** | whether the storage was had, the emitter failed where it was not |

### write

```mach
pub fun write(e: *Emitter, into: *std.collections.vector.Vector[u32], words: Words, id: u32, ty: Type, at: u64)
```

write a value of a type at a byte of the integers it is held as

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `into` | the integers, as `blank` makes them |
| `words` | the type of each |
| `id` | the value |
| `ty` | its type |
| `at` | the byte |

### tagged

```mach
pub fun tagged(e: *Emitter, ty: Type) bool
```

whether a type is a union that states cases

### chosen

```mach
pub fun chosen(e: *Emitter, into: *std.collections.vector.Vector[u32], words: Words, id: u32, ty: Type, at: u64, d: Discriminant)
```

write a value of a union that states cases at a byte of the integers it is held as, each integer that of the member
whose case the discriminant is. one no member of that case holds a byte of is of any value

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `into` | the integers, as `blank` makes them |
| `words` | the type of each |
| `id` | the value, a structure of every member |
| `ty` | the union |
| `at` | the byte |
| `d` | the discriminant beside it |

