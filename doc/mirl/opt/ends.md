[mirl](../README.md) / [opt](README.md) / **ends**

# mirl.opt.ends

whether a loop surely ends: every time it is entered, it leaves after some number of trips (doc/analysis/ends.md)

a loop ends where no path of one trip goes round inside it, so each trip comes to every block that dominates its
latches, and one of those blocks leaves it by a test (`mirl.pass.analysis.induction.tested`) that some trip surely
meets, whatever a start or bound that is no constant is (`met`). a trap or a call that never returns is no trip's end,
and a reader that must know the program does not stop inside the loop asks that itself (`mirl.opt.instance.may_stop`).

the test may stand anywhere every trip passes: at the loop's top, or at its bottom as rotation leaves it. a loop that
steps by more than one, as the pair form of the unroller leaves it (doc/analysis/unroll.md), ends where every way into
it starts a whole number of steps from the bound, which is read off the tests that send each way there (`lands`).

it costs a loop its edges, and one that steps by an even number toward a bound that is no constant the tests that
dominate each way into it as well. it edits nothing.

Source: [`src/opt/ends.mach`](../../../src/opt/ends.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`ends`](#ends) | whether loop `n` of function `f` surely ends |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NEEDS` | `u64` | `analysis.OF_LOOPS \| analysis.OF_DOMINANCE \| analysis.OF_RANGES` | the analyses the question reads, which a pass that asks it states among its needs |

## Functions

### ends

```mach
pub fun ends(c: *Context, f: Function, n: u32) res[bool, mirl.pass.refusal.Error]
```

whether loop `n` of function `f` surely ends

| Parameter | |
| :--- | :--- |
| `c` | the context of the pass that asks, whose needs hold `NEEDS` |
| `f` | the function |
| `n` | the loop, by its index in the loops analysis |
| **returns** | whether it does, false where nothing here shows it, or why an analysis was refused |

