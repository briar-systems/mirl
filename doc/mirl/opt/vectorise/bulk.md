[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **bulk**

# mirl.opt.vectorise.bulk

lower contiguous transfers to copies and fills

Source: [`src/opt/vectorise/bulk.mach`](../../../../src/opt/vectorise/bulk.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`bulk`](#bulk) | take a copy or fill loop: the copy or fill of its whole run stands for it where a trip runs and, for a copy, the arrays do not overlap the way that would tell them apart |

---

## Functions

### bulk

```mach
pub fun bulk(x: *Run, n: u32, s: *Shape, acc: *Accesses) res[bool, mirl.pass.refusal.Error]
```

take a copy or fill loop: the copy or fill of its whole run stands for it where a trip runs and, for a copy, the
arrays do not overlap the way that would tell them apart. a copy whose arrays are apart, or whose destination lies
at or below its source by a constant, needs no test, since an upward copy then gives what the loop gave, and one
whose arrays are apart may run in either order, which it states. the copy or fill states the memory as the loop's
store did: secret where it or a copy's load was marked so, and public where its store and a copy's load were and
none of its operands is secret, its length being the trip count made a value or a fill's constant (`run_bytes`).
answers whether it took the loop, which goes where its trips are constant and no test may enter it (`go_on`)

