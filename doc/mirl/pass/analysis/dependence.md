[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **dependence**

# mirl.pass.analysis.dependence

affine access relations at the induction variable's width

Source: [`src/pass/analysis/dependence.mach`](../../../../src/pass/analysis/dependence.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Term`](#term) | `rec` | one value of an index the loop does not define, times a constant |
| [`Affine`](#affine) | `rec` | an index as the latch computes it, `stride * iv + sum(times * value) + constant`, every number at the stepping parameter's width, wrapping as the index does |
| [`Series`](#series) | `rec` | a stream of equal width accesses over an affine index |
| [`Relation`](#relation) | `tag` | relation of a store to another stream |

| Functions | |
| :--- | :--- |
| [`wrapped`](#wrapped) | a number at a width of `bits`, the bits above it clear |
| [`add_term`](#add_term) | add `times` of value `v` to an index's terms, a term whose multiplier comes to zero leaving them |
| [`shares`](#shares) | whether an index holds a term of the same value and multiplier |
| [`parallel`](#parallel) | whether two indices differ only by a constant |
| [`relation`](#relation-1) | compare streams over the same induction variable |

---

## Types

### Term

```mach
pub rec Term {
    value: Value;
    times: u64;
}
```

one value of an index the loop does not define, times a constant

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the value |
| `times` | `u64` | what it is multiplied by, never zero, at the stepping parameter's width |

### Affine

```mach
pub rec Affine {
    stride:   u64;
    terms:    std.collections.vector.Vector[Term];
    constant: u64;
}
```

an index as the latch computes it, `stride * iv + sum(times * value) + constant`, every number at the stepping
parameter's width, wrapping as the index does

| Field | Type | |
| :--- | :--- | :--- |
| `stride` | `u64` | what the stepping parameter is multiplied by, in elements |
| `terms` | `std.collections.vector.Vector[Term]` | the values the loop does not define, each once |
| `constant` | `u64` | the constant added |

### Series

```mach
pub rec Series {
    base:      Value;
    index:     Affine;
    size:      u64;
    region:    Region;
    immutable: bool;
}
```

a stream of equal width accesses over an affine index

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `Value` | invariant address indexed by the loop |
| `index` | `Affine` | element index |
| `size` | `u64` | bytes per element |
| `region` | `Region` | storage and proof scope of the original access |
| `immutable` | `bool` | a load whose entire run lies in fixed storage, which no store may write |

### Relation

```mach
pub tag Relation: u8 {
    apart;
    at: u64;
    unknown;
}
```

relation of a store to another stream

| Case | Payload | |
| :--- | :--- | :--- |
| `apart` |  | no pair of iterations conflicts |
| `at` | `u64` | byte distance on the same iteration, modulo the index width |
| `unknown` |  | order must be preserved unless a runtime test proves otherwise |

## Functions

### wrapped

```mach
pub fun wrapped(x: u64, bits: u32) u64
```

a number at a width of `bits`, the bits above it clear

| Parameter | |
| :--- | :--- |
| `x` | input word |
| `bits` | index width |
| **returns** | the low bits of x |

### add_term

```mach
pub fun add_term(a: *Affine, v: Value, times: u64, bits: u32) err[mirl.pass.refusal.Error]
```

add `times` of value `v` to an index's terms, a term whose multiplier comes to zero leaving them

| Parameter | |
| :--- | :--- |
| `a` | index being formed |
| `v` | loop invariant value |
| `times` | coefficient to add |
| `bits` | index width |
| **returns** | allocation status |

### shares

```mach
pub fun shares(a: *Affine, t: Term) bool
```

whether an index holds a term of the same value and multiplier

| Parameter | |
| :--- | :--- |
| `a` | index to search |
| `t` | term to match |
| **returns** | whether the coefficient matches |

### parallel

```mach
pub fun parallel(a: *Affine, b: *Affine) bool
```

whether two indices differ only by a constant

| Parameter | |
| :--- | :--- |
| `a` | first index |
| `b` | second index |
| **returns** | whether all variable terms cancel |

### relation

```mach
pub fun relation(mem: *Memory, store: *Series, other: *Series, bits: u32) Relation
```

compare streams over the same induction variable

| Parameter | |
| :--- | :--- |
| `mem` | memory analysis for their function |
| `store` | the written stream |
| `other` | the stream compared with it |
| `bits` | width of the index and pointer arithmetic |
| **returns** | the strongest known relation |

