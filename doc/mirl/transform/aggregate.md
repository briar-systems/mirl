[mirl](../README.md) / [transform](README.md) / **aggregate**

# mirl.transform.aggregate

size limits for aggregate decomposition

Source: [`src/transform/aggregate.mach`](../../../src/transform/aggregate.mach)

| Functions | |
| :--- | :--- |
| [`word_of`](#word_of) | the widest access, in bytes, the pass moves bytes through memory in (`mirl.transform.moves`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST` | `usize` | `1024` | the most leaves one aggregate value is taken apart into under a row that states no reach (`call.reach`), as arm64ec's, which places every value by its specification alone, past which it is held in a slot of its own |

## Functions

### word_of

```mach
pub fun word_of(caps: *Capabilities) u64
```

the widest access, in bytes, the pass moves bytes through memory in (`mirl.transform.moves`)

