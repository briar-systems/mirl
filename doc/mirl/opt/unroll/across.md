[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **across**

# mirl.opt.unroll.across

what a pass of a loop's copies holds across the calls its trips make (doc/analysis/unroll.md). a call keeps the values
the code after it reads only in the registers its convention preserves, far fewer than a loop without one has, so a
value a copy adds to them may have to be stored and loaded again on every pass

Source: [`src/opt/unroll/across.mach`](../../../../src/opt/unroll/across.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Across`](#across) | `rec` | what a trip of a loop holds across the calls every trip makes |

| Functions | |
| :--- | :--- |
| [`across_of`](#across_of) | find what a trip of a loop holds across the calls every trip makes |
| [`crowded`](#crowded) | the values a pass holds past the registers its calls preserve where it holds `more` beside each chain, by bank |
| [`spilled`](#spilled) | the instructions a pass of two copies adds to spill what it holds past the registers across its calls: beside each chain it holds what the first copy adds to it while the second runs, in a chain of its own or to be added with the second's (`mirl.opt.algebraic`) |
| [`join_crowded`](#join_crowded) | take off the list the chains of a bank whose calls preserve too few registers for one a copy, which a pass keeps as one |

---

## Types

### Across

```mach
pub rec Across {
    calls: std.collections.vector.Vector[*InstructionData];
    held:  [2]u32;
}
```

what a trip of a loop holds across the calls every trip makes

| Field | Type | |
| :--- | :--- | :--- |
| `calls` | `std.collections.vector.Vector[*InstructionData]` | them |
| `held` | `[2]u32` | by bank, the most values one of them leaves live and the constants the loop holds through it |

## Functions

### across_of

```mach
pub fun across_of(x: *mirl.transform.region.Run, l: *Loops, n: u32) res[Across, mirl.pass.refusal.Error]
```

find what a trip of a loop holds across the calls every trip makes

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `l` | the function's loops |
| `n` | the loop |
| **returns** | what it holds, or why it could not be read |

### crowded

```mach
pub fun crowded(x: *mirl.transform.region.Run, a: *Across, head: Block, chains: *std.collections.vector.Vector[Chain], more: usize, out: *usize) err[mirl.pass.refusal.Error]
```

the values a pass holds past the registers its calls preserve where it holds `more` beside each chain, by bank. a
chain the calls preserve no register for is stored and loaded on every trip as the loop stands, and so is each value
that takes its place, so none of those counts

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `a` | what a trip holds |
| `head` | the loop's header |
| `chains` | the chains it carries |
| `more` | how many values beside each chain |
| `out` | a count for each bank |
| **returns** | ok, or why what a call preserves could not be read |

### spilled

```mach
pub fun spilled(x: *mirl.transform.region.Run, a: *Across, head: Block, chains: *std.collections.vector.Vector[Chain]) res[usize, mirl.pass.refusal.Error]
```

the instructions a pass of two copies adds to spill what it holds past the registers across its calls: beside each chain
it holds what the first copy adds to it while the second runs, in a chain of its own or to be added with the second's
(`mirl.opt.algebraic`). a pass of more copies has no such count: it splits a chain only where every one fits, and adds
to one it keeps whole as each copy runs, holding what a trip does

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `a` | what a trip holds |
| `head` | the loop's header |
| `chains` | the chains it carries |
| **returns** | how many, or why what a call preserves could not be read |

### join_crowded

```mach
pub fun join_crowded(x: *mirl.transform.region.Run, a: *Across, head: Block, chains: *std.collections.vector.Vector[Chain], ways: usize) err[mirl.pass.refusal.Error]
```

take off the list the chains of a bank whose calls preserve too few registers for one a copy, which a pass keeps as one

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `a` | what a trip holds |
| `head` | the loop's header |
| `chains` | the chains it carries |
| `ways` | the copies a pass runs |
| **returns** | ok, or why what a call preserves could not be read |

