[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **power**

# mirl.pass.analysis.power

powers of two: whether an integer value holds exactly one set bit where a block reads it

a value holds at most one set bit where it is a constant that does, a left
shift of one by a count its range keeps below the width, an unsigned widening
of such a value or a select of two, or where the range of a test of it says
so: `v & (v - 1)`, the subtraction spelled either way, whose range is zero,
or a population count of `v` whose range is at most one. it is not zero where
its own range holds no zero, or the range of a population count of it holds
none. a power of two is both.

a test is found among the uses of `v`, and its range is the range analysis'
answer at the reading block, so every comparison whose branch edge dominates
the reader counts, written in whichever form the analysis narrows. the test
need not dominate the reader: it is a function of `v` alone, so what its range
holds of it holds wherever `v` is read. every answer is sound alone: a value
no rule reaches, or a query past the fixed depth or count of uses, answers no.

Source: [`src/pass/analysis/power.mach`](../../../../src/pass/analysis/power.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Functions | |
| :--- | :--- |
| [`power_at`](#power_at) | whether an integer value is a power of two where a block reads it |

---

## Functions

### power_at

```mach
pub fun power_at(r: *Ranges, v: Value, at: Block) res[bool, mirl.pass.refusal.Error]
```

whether an integer value is a power of two where a block reads it

| Parameter | |
| :--- | :--- |
| `r` | the ranges of the function |
| `v` | the value |
| `at` | the block that reads it |
| **returns** | whether it holds exactly one set bit there, or why the query was refused: a value or block the function does not have, or a value that is not an integer |

