[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **few**

# mirl.opt.unroll.few

the loop of few trips: a counted loop every way into which leaves fewer trips than a pass of its copies runs, as the
loop for the rest a loop over vectors leaves. a pass loop made for it would never run, so the pair form leaves it as
it stands (doc/analysis/unroll.md). `few` reads the trips off how each edge into the loop was made, so a loop some
edge enters with any number of trips, as one that is also the way for arrays that overlap, is none

Source: [`src/opt/unroll/few.mach`](../../../../src/opt/unroll/few.mach)

Uses types from [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`few`](#few) | whether every edge into a counted loop stepping up by one enters it fewer than a pass of `p.ways` trips from its bound, its test ahead of the trip |

---

## Functions

### few

```mach
pub fun few(x: *mirl.transform.region.Run, p: *Paired) bool
```

whether every edge into a counted loop stepping up by one enters it fewer than a pass of `p.ways` trips from its
bound, its test ahead of the trip

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `p` | the loop, its ways chosen |
| **returns** | whether a pass loop made for it would never run |

