[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **fields**

# mirl.opt.unroll.fields

the price of spreading a straight-line loop over a fixed table. ask the folder about just one operation on
fields of the row, without making constants or following its result (doc/analysis/unroll.md)

Source: [`src/opt/unroll/fields.mach`](../../../../src/opt/unroll/fields.mach)

Uses types from [`mirl.pass.analysis.induction`](../../pass/analysis/induction.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`worth`](#worth) | whether one direct operation on fixed fields folds on every trip, at the target's precision and nan rule |

---

## Functions

### worth

```mach
pub fun worth(x: *mirl.transform.region.Run, ind: *mirl.pass.analysis.induction.Inductions, head: Block, p: *Spread, limit: usize) res[bool, mirl.pass.refusal.Error]
```

whether one direct operation on fixed fields folds on every trip, at the target's precision and nan rule

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `ind` | its inductions |
| `head` | the loop's header |
| `p` | the full plan without early exits |
| `limit` | the most work to leave across all copies |
| **returns** | whether to spread it, or why the query failed |

