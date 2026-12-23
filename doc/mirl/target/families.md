[mirl](../README.md) / [target](README.md) / **families**

# mirl.target.families

the family registry: every target family mirl serves, one row each

a target is served by the one family that admits its declarations. none or
several is refused as unserved, so no family is a default and no order of
the rows decides. the pass schedule a target runs is the neutral prefix and
its family's rows over the build the family opened, made once per build
in mirl.target.compile's `Prepared`, which a compilation and a run of the
schedule alone both read.

an opcode row a family lists is that family's own, and only a target a
family that lists it serves admits it, as the register and wasm families both
read an inline assembly block. a row no family lists is a core row every
target admits.

Source: [`src/target/families.mach`](../../../src/target/families.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Owners`](#owners) | `rec` | each opcode row a registry's families list, keyed by the row's identity |

| Functions | |
| :--- | :--- |
| [`rows`](#rows) | the registry |
| [`serving`](#serving) | the one family of a registry that admits a target with these declarations |
| [`owners`](#owners-1) | index the opcode rows a registry's families list by their owners |
| [`dnit`](#dnit) | give back what `owners` made |
| [`admits`](#admits) | whether a target admits a row: a core row stands on every target, and a family's row only on a target a family that lists it serves, told by identity |
| [`foreign`](#foreign) | the first instruction of a module whose row a family that does not serve the target owns, none when the target admits every one |
| [`served`](#served) | the family of mirl's registry that serves a target |

---

## Types

### Owners

```mach
pub rec Owners {
    by: std.collections.map.MapBy[*Row, bool];
}
```

each opcode row a registry's families list, keyed by the row's identity

| Field | Type | |
| :--- | :--- | :--- |
| `by` | `std.collections.map.MapBy[*Row, bool]` | every listed row |

## Functions

### rows

```mach
pub fun rows() Slice[*Family]
```

the registry

### serving

```mach
pub fun serving(registry: Slice[*Family], c: *Capabilities) res[*Family, Error]
```

the one family of a registry that admits a target with these declarations

| Parameter | |
| :--- | :--- |
| `registry` | the families |
| `c` | the target's declarations |
| **returns** | the family, or why no one family serves it |

### owners

```mach
pub fun owners(a: *std.allocator.Allocator, registry: Slice[*Family]) res[Owners, Error]
```

index the opcode rows a registry's families list by their owners

| Parameter | |
| :--- | :--- |
| `a` | the allocator the index takes |
| `registry` | the families |
| **returns** | the index, released with `dnit`, or why there is none, after which nothing is held |

### dnit

```mach
pub fun dnit(o: *Owners)
```

give back what `owners` made

### admits

```mach
pub fun admits(o: *Owners, serving: opt[*Family], r: *Row) bool
```

whether a target admits a row: a core row stands on every target, and a
family's row only on a target a family that lists it serves, told by identity

| Parameter | |
| :--- | :--- |
| `o` | the owners of the registry's rows |
| `serving` | the family that serves the target, none when no one family does |
| `r` | the row |

### foreign

```mach
pub fun foreign(o: *Owners, serving: opt[*Family], m: *Module) opt[Foreign]
```

the first instruction of a module whose row a family that does not serve
the target owns, none when the target admits every one

| Parameter | |
| :--- | :--- |
| `o` | the owners of the registry's rows |
| `serving` | the family that serves the target, none when no one family does |
| `m` | the module |

### served

```mach
pub fun served(t: *Target) res[*Family, Error]
```

the family of mirl's registry that serves a target

