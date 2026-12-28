[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **writer**

# mirl.target.wasm.writer

the hand-over of wasm instructions to masc, one at a time

every instruction is a row of masc's wasm set and its operand values,
encoded by masc's codec under the build's context and observed by the
stream that context holds, so a label's depth, a local, a type and a
memory's address width are the stream's to check. mirl never encodes a
byte: a body's locals vector and its code are masc's encoding. a writer
keeps the first refusal and encodes nothing after it, so a run of
instructions is checked once at its end. an index, a type or an address
that names a symbol of a relocatable object is a symbolic operand, which
masc writes as its site's padded zero and records a fixup of, at the
site's offset in the writer's bytes. each instruction encoded notes the
extensions of the first alternative of its row's requirement the context
meets as features the module uses, which its target features section states.

Source: [`src/target/wasm/writer.mach`](../../../../src/target/wasm/writer.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Features`](#features) | `rec` | the target features of a module's code (tool-conventions, Linking.md, "Target Features Section") |
| [`Writer`](#writer) | `rec` | where instructions are encoded |

| Functions | |
| :--- | :--- |
| [`no_features`](#no_features) | no features |
| [`uses`](#uses) | a feature used, by its extension's row in masc's wasm catalog |
| [`note`](#note) | the extensions of the first alternative of a row's requirement a context meets, as features used |
| [`init`](#init) | a writer of no bytes under a context, noting the module's features |
| [`dnit`](#dnit) | give back what a writer holds |
| [`put`](#put) | the instruction of row `r` and `count` operand values at `values` |
| [`plain`](#plain) | an instruction of no operands |
| [`one`](#one) | an instruction of one operand |
| [`index`](#index) | an instruction of one index operand: a local, a global, a function or a label's depth |
| [`immediate`](#immediate) | an instruction of one immediate, a constant or a float's bits |
| [`i32`](#i32) | an i32.const of the low 32 bits of `n` |
| [`i64`](#i64) | an i64.const of `n` |
| [`memory`](#memory) | an access of memory 0 at an offset, its alignment in bytes |
| [`memory_lane`](#memory_lane) | an access of memory 0 at an offset, its alignment in bytes, by one lane of a vector |
| [`begin`](#begin) | a block, loop or if of no type |
| [`begin_valued`](#begin_valued) | a block, loop or if of one result of a value type |
| [`table`](#table) | a br_table of label depths, the default last |
| [`indirect`](#indirect) | an indirect call of row `r`, a call or a tail call, of a function type, its index or a symbol of it, through table 0 |
| [`memories`](#memories) | an instruction of row `r` on memory 0 alone, its `count` memory indices left out, as memory.copy's two and memory.fill's one |
| [`locals`](#locals) | a locals vector: each run of locals of one value type as its count and its type, encoded as masc encodes it |

---

## Types

### Features

```mach
pub rec Features {
    used:   u64;
    single: bool;
}
```

the target features of a module's code (tool-conventions, Linking.md,
"Target Features Section")

| Field | Type | |
| :--- | :--- | :--- |
| `used` | `u64` | a bit per extension of masc's wasm catalog the code uses, by its row |
| `single` | `bool` | the code relies on one thread running, as an atomic access written as an ordinary one does, so no shared memory may hold it |

### Writer

```mach
pub rec Writer {
    codec:    *masc.core.dispatch.Codec;
    ctx:      *masc.core.state.Context;
    out:      std.collections.vector.Vector[u8];
    fixups:   std.collections.vector.Vector[masc.core.field.Fixup];
    observe:  bool;
    features: *Features;
    refused:  opt[str];
    last:     usize;
}
```

where instructions are encoded

| Field | Type | |
| :--- | :--- | :--- |
| `codec` | `*masc.core.dispatch.Codec` | the codec of the build's set |
| `ctx` | `*masc.core.state.Context` | the build's context, whose stream holds the module |
| `out` | `std.collections.vector.Vector[u8]` | the bytes of the body or expression being written |
| `fixups` | `std.collections.vector.Vector[masc.core.field.Fixup]` | a fixup at the padded site of each symbolic operand, its offset from the start of `out` |
| `observe` | `bool` | whether each instruction is observed by the stream, as a body's are and a constant expression's are not |
| `features` | `*Features` | the module's features, which each instruction encoded notes |
| `refused` | `opt[str]` | the first refusal, after which nothing is encoded |
| `last` | `usize` | where the instruction encoded last starts in `out` |

## Functions

### no_features

```mach
pub fun no_features() Features
```

no features

### uses

```mach
pub fun uses(f: *Features, id: masc.core.requirement.Id)
```

a feature used, by its extension's row in masc's wasm catalog

### note

```mach
pub fun note(f: *Features, ctx: *masc.core.state.Context, r: *masc.core.row.Row)
```

the extensions of the first alternative of a row's requirement a context
meets, as features used. a row admitted under the context meets one

### init

```mach
pub fun init(a: *std.allocator.Allocator, codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, features: *Features) Writer
```

a writer of no bytes under a context, noting the module's features

### dnit

```mach
pub fun dnit(w: *Writer)
```

give back what a writer holds

### put

```mach
pub fun put(w: *Writer, r: u32, values: *masc.core.operand.Value, count: u32)
```

the instruction of row `r` and `count` operand values at `values`

### plain

```mach
pub fun plain(w: *Writer, r: u32)
```

an instruction of no operands

### one

```mach
pub fun one(w: *Writer, r: u32, value: masc.core.operand.Value)
```

an instruction of one operand

### index

```mach
pub fun index(w: *Writer, r: u32, n: u32)
```

an instruction of one index operand: a local, a global, a function or a label's depth

### immediate

```mach
pub fun immediate(w: *Writer, r: u32, n: i64)
```

an instruction of one immediate, a constant or a float's bits

### i32

```mach
pub fun i32(w: *Writer, n: i64)
```

an i32.const of the low 32 bits of `n`

### i64

```mach
pub fun i64(w: *Writer, n: i64)
```

an i64.const of `n`

### memory

```mach
pub fun memory(w: *Writer, r: u32, offset: u64, align: u64)
```

an access of memory 0 at an offset, its alignment in bytes

### memory_lane

```mach
pub fun memory_lane(w: *Writer, r: u32, offset: u64, align: u64, lane: u32)
```

an access of memory 0 at an offset, its alignment in bytes, by one lane of a vector

### begin

```mach
pub fun begin(w: *Writer, r: u32)
```

a block, loop or if of no type

### begin_valued

```mach
pub fun begin_valued(w: *Writer, r: u32, valtype: u32)
```

a block, loop or if of one result of a value type

### table

```mach
pub fun table(w: *Writer, a: *std.allocator.Allocator, depths: *std.collections.vector.Vector[u32])
```

a br_table of label depths, the default last

### indirect

```mach
pub fun indirect(w: *Writer, r: u32, type: masc.core.operand.Value)
```

an indirect call of row `r`, a call or a tail call, of a function type, its
index or a symbol of it, through table 0

### memories

```mach
pub fun memories(w: *Writer, r: u32, count: u32)
```

an instruction of row `r` on memory 0 alone, its `count` memory indices left out, as memory.copy's two and
memory.fill's one

### locals

```mach
pub fun locals(out: *std.collections.vector.Vector[u8], types: *std.collections.vector.Vector[u32])
```

a locals vector: each run of locals of one value type as its count and its
type, encoded as masc encodes it

