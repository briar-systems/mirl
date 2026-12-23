[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **sink**

# mirl.ir.text.sink

a writer that keeps every byte written to it, for text read back in memory

Source: [`src/ir/text/sink.mach`](../../../../src/ir/text/sink.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Sink`](#sink) | `rec` | the bytes written so far |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty sink taking its storage from a |
| [`dnit`](#dnit) | give back the sink's storage |
| [`writer`](#writer) | a writer appending to s, which must outlive it |
| [`view`](#view) | the bytes written so far, valid until the next write |

---

## Types

### Sink

```mach
pub rec Sink {
    bytes: std.collections.vector.Vector[char];
}
```

the bytes written so far

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `std.collections.vector.Vector[char]` | every byte written, in order |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Sink
```

an empty sink taking its storage from a

### dnit

```mach
pub fun dnit(s: *Sink) err[std.allocator.Error]
```

give back the sink's storage

### writer

```mach
pub fun writer(s: *Sink) std.io.writer.Writer
```

a writer appending to s, which must outlive it

### view

```mach
pub fun view(s: *Sink) View
```

the bytes written so far, valid until the next write

