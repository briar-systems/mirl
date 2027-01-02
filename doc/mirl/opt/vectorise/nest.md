[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **nest**

# mirl.opt.vectorise.nest

lanes of a loop around another loop: several outer trips run side by side, each with its own inner loop, which runs as
many trips for each, or as many as each lane's data make (`nest.parting`). it takes what no lane of the inner loop can,
a float sum among it, as each lane adds in the source's order. what runs around the inner loop runs for all lanes together where it can, and otherwise for each lane in
its turn (`nest.ahead`)

the nest is read (`nest.read`), its lanes chosen (`nest.width`) and each count of them emitted (`nest.emit`), the
widest first, ahead of the nest as it was, which runs the outer trips left over and every one where a test ahead finds
that two accesses may meet.

Source: [`src/opt/vectorise/nest.mach`](../../../../src/opt/vectorise/nest.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`take`](#take) | run the outer trips of loop `n` in lanes, where it is a nest the form reads and a count of them pays, answering whether it did |

---

## Functions

### take

```mach
pub fun take(x: *Run, ind: *Inductions, n: u32, heads: *std.collections.map.Map[Block, bool]) res[bool, mirl.pass.refusal.Error]
```

run the outer trips of loop `n` in lanes, where it is a nest the form reads and a count of them pays, answering
whether it did. the lanes run what comes after the inner loop together where they can, and take turns at it otherwise,
which fits whatever the lanes can do together and more. a nest it takes is said to run in lanes, and how many, and one
it reads and does not take is given a remark of why (`told`)

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `ind` | the function's inductions |
| `n` | the loop |
| `heads` | given the headers of the loops made inside the lanes' trips, which are no loops to take |
| **returns** | whether the nest was taken, or why it could not be read or made |

