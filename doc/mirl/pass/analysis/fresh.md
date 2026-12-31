[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **fresh**

# mirl.pass.analysis.fresh

fresh objects and parameter origins

Source: [`src/pass/analysis/fresh.mach`](../../../../src/pass/analysis/fresh.mach)

Uses types from [`mirl.ir.module`](../../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Fresh`](#fresh) | `rec` | the fresh objects of one function |

| Functions | |
| :--- | :--- |
| [`root_of`](#root_of) | the origin that is the root of proof `p`, none where the walk follows none for it |
| [`derived_of`](#derived_of) | the origins a value is or is formed from, as a mask by bit, none for an unknown value |
| [`copy_of`](#copy_of) | the fresh object a value is the pointer to exactly, none where it is no copy of one, a copy of a promise's root, which names no object, or unknown |
| [`apart_of`](#apart_of) | the origins whose objects a value never points into, as a mask by bit, none for an unknown value |
| [`held`](#held) | whether origin `k` is a held result, whose object only the values it is held apart from (`apart_of`) are apart from, another origin's pointer included: the callee it came from may have made the object by a call that is an origin itself |
| [`uncaptured`](#uncaptured) | whether no use in the function lets origin `k`'s pointer out |
| [`origin`](#origin) | the call result origin `k` is |
| [`dnit`](#dnit) | give back what the facts hold |
| [`compute`](#compute) | the fresh objects of function `f` and the values apart from them |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no origin |
| `MOST` | `u32` | `64` | the most origins a function's walk follows, one bit of a mask each |

## Types

### Fresh

```mach
pub rec Fresh {
    origins:  std.collections.vector.Vector[Value];
    proofs:   std.collections.vector.Vector[u32];
    copies:   std.collections.vector.Vector[u32];
    derived:  std.collections.vector.Vector[u64];
    apart:    std.collections.vector.Vector[u64];
    scoped:   u64;
    captured: u64;
    stamp:    Stamp;
}
```

the fresh objects of one function

| Field | Type | |
| :--- | :--- | :--- |
| `origins` | `std.collections.vector.Vector[Value]` | the call result or root parameter each origin is, by its bit |
| `proofs` | `std.collections.vector.Vector[u32]` | for each origin, the proof of the promise whose root it is, or NONE for a fresh object |
| `copies` | `std.collections.vector.Vector[u32]` | for each value, the bit of the origin whose pointer it is exactly, or NONE |
| `derived` | `std.collections.vector.Vector[u64]` | for each value, the origins whose pointer it is or is formed from |
| `apart` | `std.collections.vector.Vector[u64]` | for each value, the origins whose objects it never points into |
| `scoped` | `u64` | the origins that are held results, whose objects the values a callee expanded in place made may address too |
| `captured` | `u64` | the origins whose pointer some use lets out |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |

## Functions

### root_of

```mach
pub fun root_of(fr: *Fresh, p: u32) opt[u32]
```

the origin that is the root of proof `p`, none where the walk follows none for it

### derived_of

```mach
pub fun derived_of(fr: *Fresh, v: Value) u64
```

the origins a value is or is formed from, as a mask by bit, none for an unknown value

### copy_of

```mach
pub fun copy_of(fr: *Fresh, v: Value) opt[u32]
```

the fresh object a value is the pointer to exactly, none where it is no copy of one, a copy of a promise's root, which
names no object, or unknown

### apart_of

```mach
pub fun apart_of(fr: *Fresh, v: Value) u64
```

the origins whose objects a value never points into, as a mask by bit, none for an unknown value

### held

```mach
pub fun held(fr: *Fresh, k: u32) bool
```

whether origin `k` is a held result, whose object only the values it is held apart from (`apart_of`) are apart from,
another origin's pointer included: the callee it came from may have made the object by a call that is an origin itself

### uncaptured

```mach
pub fun uncaptured(fr: *Fresh, k: u32) bool
```

whether no use in the function lets origin `k`'s pointer out

### origin

```mach
pub fun origin(fr: *Fresh, k: u32) Value
```

the call result origin `k` is

### dnit

```mach
pub fun dnit(fr: *Fresh) err[std.allocator.Error]
```

give back what the facts hold

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, m: *Module, l: Layout, f: Function, g: *Graph, dom: *Dominance, ad: *Addresses, facts: *std.collections.vector.Vector[Footprint]) res[Fresh, mirl.ir.module.Error]
```

the fresh objects of function `f` and the values apart from them

| Parameter | |
| :--- | :--- |
| `a` | the allocator the facts take storage from |
| `m` | the module |
| `l` | its layout for the target |
| `f` | the function |
| `g` | its graph |
| `dom` | its dominator tree |
| `ad` | its slots' addresses |
| `facts` | direct call summaries for this pipeline |
| **returns** | the facts, or the allocator's refusal |

