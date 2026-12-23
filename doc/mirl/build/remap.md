[mirl](../README.md) / [build](README.md) / **remap**

# mirl.build.remap

the values and blocks a copy stands for, from the source to the copy

Source: [`src/build/remap.mach`](../../../src/build/remap.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Remap`](#remap) | `rec` | a map from source values and blocks to their copies |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty map |
| [`dnit`](#dnit) | release a map |
| [`bind_value`](#bind_value) | bind a source value to its copy |
| [`bind_block`](#bind_block) | bind a source block to its copy |
| [`value`](#value) | the copy of a source value, none when unbound |
| [`block`](#block) | the copy of a source block, none when unbound |

---

## Types

### Remap

```mach
pub rec Remap {
    values: std.collections.map.Map[u32, Value];
    blocks: std.collections.map.Map[u32, Block];
}
```

a map from source values and blocks to their copies

| Field | Type | |
| :--- | :--- | :--- |
| `values` | `std.collections.map.Map[u32, Value]` | each source value's copy, keyed by its index |
| `blocks` | `std.collections.map.Map[u32, Block]` | each source block's copy, keyed by its index |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Remap
```

an empty map

### dnit

```mach
pub fun dnit(r: *Remap) err[std.allocator.Error]
```

release a map

### bind_value

```mach
pub fun bind_value(r: *Remap, from: Value, to: Value) err[std.allocator.Error]
```

bind a source value to its copy

### bind_block

```mach
pub fun bind_block(r: *Remap, from: Block, to: Block) err[std.allocator.Error]
```

bind a source block to its copy

### value

```mach
pub fun value(r: *Remap, from: Value) opt[Value]
```

the copy of a source value, none when unbound

### block

```mach
pub fun block(r: *Remap, from: Block) opt[Block]
```

the copy of a source block, none when unbound

