[mirl](../README.md) / [ir](README.md) / **contents**

# mirl.ir.contents

what a body holds: every opcode it made an instruction of and every type it
gave a value or named in an immediate

mirl.ir.body records each one as it makes the instruction, value or
parameter, and nothing takes one out, so the contents hold at least what the
body holds at any time. a pass that rewrites only some opcodes or types asks
the contents first and leaves a body that holds none of them unwalked.

Source: [`src/ir/contents.mach`](../../../src/ir/contents.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Ids`](#ids) | `def` | a set of ids, bit i of word i / 64 holding id i |
| [`Contents`](#contents) | `rec` | the opcodes and types a body was given |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no contents, growing in an allocator |
| [`dnit`](#dnit) | give back the contents' storage |
| [`add`](#add) | add id `x` to a set, growing it to reach it |
| [`holds`](#holds) | whether a set holds id `x` |
| [`seek`](#seek) | move `at` to the least id of a set at or past it |
| [`note_opcode`](#note_opcode) | record an opcode in a body's contents |
| [`note_type`](#note_type) | record a type in a body's contents |
| [`has_opcode`](#has_opcode) | whether a body's contents hold an opcode |

---

## Types

### Ids

```mach
pub def Ids: std.collections.vector.Vector[u64]
```

a set of ids, bit i of word i / 64 holding id i

### Contents

```mach
pub rec Contents {
    opcodes: Ids;
    types:   Ids;
}
```

the opcodes and types a body was given

| Field | Type | |
| :--- | :--- | :--- |
| `opcodes` | `Ids` | every opcode it made an instruction of |
| `types` | `Ids` | every type it gave a value or named in an immediate |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Contents
```

no contents, growing in an allocator

### dnit

```mach
pub fun dnit(c: *Contents) err[std.allocator.Error]
```

give back the contents' storage

### add

```mach
pub fun add(s: *Ids, x: u32) err[std.allocator.Error]
```

add id `x` to a set, growing it to reach it

### holds

```mach
pub fun holds(s: *Ids, x: u32) bool
```

whether a set holds id `x`

### seek

```mach
pub fun seek(s: *Ids, at: *u32) bool
```

move `at` to the least id of a set at or past it

| Parameter | |
| :--- | :--- |
| `s` | the set |
| `at` | where the search starts, the id found on return |
| **returns** | whether one was found |

### note_opcode

```mach
pub fun note_opcode(c: *Contents, op: Opcode) err[std.allocator.Error]
```

record an opcode in a body's contents

### note_type

```mach
pub fun note_type(c: *Contents, ty: Type) err[std.allocator.Error]
```

record a type in a body's contents

### has_opcode

```mach
pub fun has_opcode(c: *Contents, op: Opcode) bool
```

whether a body's contents hold an opcode

