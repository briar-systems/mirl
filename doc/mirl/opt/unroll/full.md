[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **full**

# mirl.opt.unroll.full

the full form: a counted loop of a few known trips that other blocks leave too, run as one copy per trip and the loop
itself gone (doc/analysis/unroll.md). `full_of` reads whether a loop takes it, and `mirl.opt.unroll.spread` runs it

Source: [`src/opt/unroll/full.mach`](../../../../src/opt/unroll/full.mach)

Uses types from [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`full_of`](#full_of) | the full form of a counted loop that other blocks leave too |

---

## Functions

### full_of

```mach
pub fun full_of(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, n: u32) res[opt[Spread], std.allocator.Error]
```

the full form of a counted loop that other blocks leave too. every edge into it passes one constant start and its
bound is a constant, so each trip's value of the stepping parameter and the outcome of each trip's test are known,
and the trips are at most MOST. each block its exits leave to is entered from the loop alone, and its copies, one per
trip and one more whose test leaves, hold at most BUDGET instructions together

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `n` | the loop |
| **returns** | the plan, its shape full, none where the loop is not one the form takes, or the allocator's refusal |

