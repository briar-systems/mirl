[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **overwrite**

# mirl.pass.analysis.overwrite

whole-slot overwrites by scalar loops (doc/analysis/memory.md)

Source: [`src/pass/analysis/overwrite.mach`](../../../../src/pass/analysis/overwrite.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Producer`](#producer) | `rec` | a loop that writes each byte of one private slot exactly once before leaving, without reading it |

| Functions | |
| :--- | :--- |
| [`producer`](#producer-1) | a whole-slot overwrite from the end of the preheader to the loop's exit |

---

## Types

### Producer

```mach
pub rec Producer {
    entry: Block;
    slot:  Instruction;
    store: Instruction;
    index: Value;
    trips: u64;
    width: u64;
}
```

a loop that writes each byte of one private slot exactly once before leaving, without reading it

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `Block` | the block outside the loop whose only edge enters its header |
| `slot` | `Instruction` | the alloca |
| `store` | `Instruction` | the one store of each trip |
| `index` | `Value` | the header parameter that counts the trips from zero by one |
| `trips` | `u64` | the number of trips on the way to the exit |
| `width` | `u64` | the bytes written on trip `index`, at byte offset `index * width` |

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

