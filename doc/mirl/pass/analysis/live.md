[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **live**

# mirl.pass.analysis.live

liveness of ir values: which values are live into and out of each block

it reads the body and the graph view alone, so it needs no register file
and serves every family that assigns values to storage of its own, as
registers or locals. a value is defined by its block parameter at the top
of its block or by its instruction where it stands. an instruction reads its
operands and its edges' arguments where it stands, so an argument is live up
to the edge that passes it and no further, and a block parameter is defined
by the edge into it, never live into its block. a constant is defined by no
block and is no member of any set, and a value binding record is no use.

the sets are the backward dataflow of mirl.ir.cfg.flow over every block,
held as lists. with b blocks, v values, u operands and arguments and l the
values live into or out of a block, summed over the blocks, they take
O(v + b + u + l) and the edges of each block a value is live into. a query
lists a block's values.

Source: [`src/pass/analysis/live.mach`](../../../../src/pass/analysis/live.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Liveness`](#liveness) | `rec` | the values live into and out of each block of a function |

| Functions | |
| :--- | :--- |
| [`compute`](#compute) | the liveness of a function's values |
| [`dnit`](#dnit) | give back a liveness's storage |
| [`known`](#known) | how many values the body had, each one the liveness knows below it |
| [`into`](#into) | the values live into block k, after its parameters, ascending |
| [`out_of`](#out_of) | the values live out of block k, after its last instruction, ascending |

---

## Types

### Liveness

```mach
pub rec Liveness {
    values:   u32;
    live_in:  Lists[u32];
    live_out: Lists[u32];
    stamp:    Stamp;
}
```

the values live into and out of each block of a function

| Field | Type | |
| :--- | :--- | :--- |
| `values` | `u32` | how many values the body had, each below it |
| `live_in` | `Lists[u32]` | per block, the values live on entry, after its parameters, ascending |
| `live_out` | `Lists[u32]` | per block, the values live on exit, after its last instruction, ascending |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |

## Functions

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, b: *Body, g: *Graph) res[Liveness, std.allocator.Error]
```

the liveness of a function's values

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `b` | the function's body |
| `g` | its graph view |
| **returns** | the liveness, or the allocator's refusal |

### dnit

```mach
pub fun dnit(l: *Liveness) err[std.allocator.Error]
```

give back a liveness's storage

### known

```mach
pub fun known(l: *Liveness) u32
```

how many values the body had, each one the liveness knows below it

### into

```mach
pub fun into(l: *Liveness, k: u32) Slice[u32]
```

the values live into block k, after its parameters, ascending

### out_of

```mach
pub fun out_of(l: *Liveness, k: u32) Slice[u32]
```

the values live out of block k, after its last instruction, ascending

