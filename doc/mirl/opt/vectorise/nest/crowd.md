[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **crowd**

# mirl.opt.vectorise.nest.crowd

what an inner trip's vectors take where its registers do not hold them all at once

a vector of more lanes than a register holds fills several, so as the lanes grow the trip comes to hold more than there
are. what it holds past them lies in memory. what it only reads is loaded where it is read, by an instruction of its
own but where the operation reads memory itself (`mirl.target.folding`), and what the trip makes is stored first. so a
count is weighed with those loads and stores and not turned down for needing them. where each vector fills one register
the narrower counts need as many as this one, so nothing is said of it.

Source: [`src/opt/vectorise/nest/crowd.mach`](../../../../../src/opt/vectorise/nest/crowd.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`crowding`](#crowding) | the instructions an inner trip takes at `c` lanes to load and store what `registers` do not hold |

---

## Functions

### crowding

```mach
pub fun crowding(x: *Run, nest: *Nest, by: *Plan, c: u32, registers: u64) res[u64, mirl.pass.refusal.Error]
```

the instructions an inner trip takes at `c` lanes to load and store what `registers` do not hold

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest |
| `by` | the plan of its inner trip |
| `c` | the lanes |
| `registers` | how many hold vectors |
| **returns** | the instructions, zero where each vector fills one register or all are held |

