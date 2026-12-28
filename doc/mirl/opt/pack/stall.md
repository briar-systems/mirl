[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **stall**

# mirl.opt.pack.stall

whether a vector load of a run would wait for narrower stores still on their way to memory (doc/analysis/pack.md)

Source: [`src/opt/pack/stall.mach`](../../../../src/opt/pack/stall.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`stalls`](#stalls) | whether a vector load of a run of loads would wait: a store on a way back from the run's first load, one of the `WINDOW` nearest, writes some of the bytes it reads and not all of them |

---

## Functions

### stalls

```mach
pub fun stalls(w: *Work, head: Instruction, run: Place) res[bool, mirl.pass.refusal.Error]
```

whether a vector load of a run of loads would wait: a store on a way back from the run's first load, one of the
`WINDOW` nearest, writes some of the bytes it reads and not all of them. a processor gives a load what a store still on
its way to memory writes only where that one store holds every byte of it, so each lane loaded alone is given what was
written to it, and the vector load waits for every one of the stores. where the group is judged, the stores met are
noted as those it read

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `head` | the load of the run that stands first in its block |
| `run` | the bytes the vector load reads |
| **returns** | whether one does, or why the memory analysis refused |

