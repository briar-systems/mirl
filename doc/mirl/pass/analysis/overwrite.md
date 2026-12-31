[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **overwrite**

# mirl.pass.analysis.overwrite

whole-slot overwrites by scalar loops (doc/analysis/memory.md)

Source: [`src/pass/analysis/overwrite.mach`](../../../../src/pass/analysis/overwrite.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Field`](#field) | `rec` | one scalar store within a trip, writing `size` bytes at byte offset `index * stride + offset` |
| [`Producer`](#producer) | `rec` | a loop that writes each byte of one private slot exactly once before leaving, without reading it |

| Functions | |
| :--- | :--- |
| [`producer`](#producer-1) | a whole-slot overwrite from the end of the preheader to the loop's exit |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MAX_FIELDS` | `usize` | `8` | most scalar field stores tracked per trip of one private slot overwrite |

## Types

### Field

```mach
pub rec Field {
    store:  Instruction;
    offset: u64;
    size:   u64;
}
```

one scalar store within a trip, writing `size` bytes at byte offset `index * stride + offset`

| Field | Type | |
| :--- | :--- | :--- |
| `store` | `Instruction` | the plain store instruction |
| `offset` | `u64` | byte offset within the trip's element |
| `size` | `u64` | bytes written by the store |

### Producer

```mach
pub rec Producer {
    entry:  Block;
    slot:   Instruction;
    index:  Value;
    trips:  u64;
    stride: u64;
    count:  u32;
    fields: [MAX_FIELDS]Field;
}
```

a loop that writes each byte of one private slot exactly once before leaving, without reading it

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `Block` | the block outside the loop whose only edge enters its header |
| `slot` | `Instruction` | the alloca |
| `index` | `Value` | the header parameter that counts the trips from zero by one |
| `trips` | `u64` | the number of trips on the way to the exit |
| `stride` | `u64` | the bytes covered by each trip, equal to the slot size divided by `trips` |
| `count` | `u32` | number of disjoint scalar field stores in `fields`, in execution order |
| `fields` | `[MAX_FIELDS]Field` | the field stores of each trip, covering `[0, stride)` with no overlap or gap |

## Functions

### producer

```mach
pub fun producer(mem: *Memory, b: *Body, ind: *Inductions, lp: u32) res[opt[Producer], mirl.pass.refusal.Error]
```

a whole-slot overwrite from the end of the preheader to the loop's exit. this says nothing about reads in the
preheader or about whether other effects of the trip may be moved

| Parameter | |
| :--- | :--- |
| `mem` | the function's memory analysis |
| `b` | its body |
| `ind` | its inductions, at the same revision |
| `lp` | the loop in `mem.r.l` |
| **returns** | the overwrite, none where not proved, or why a query was refused |

