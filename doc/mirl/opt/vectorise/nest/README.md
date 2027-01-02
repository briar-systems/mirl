[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / **nest**

# mirl.opt.vectorise.nest

lanes of a loop around another loop: several outer trips run side by side, each with its own inner loop, which runs as
many trips for each. it takes what no lane of the inner loop can, a float sum among it, as each lane adds in the
source's order. what runs around the inner loop runs for all lanes together where it can, and otherwise for each lane in
its turn (`nest.ahead`)

the nest is read (`nest.read`), its lanes chosen (`nest.width`) and each count of them emitted (`nest.emit`), the
widest first, ahead of the nest as it was, which runs the outer trips left over and every one where a test ahead finds
that two accesses may meet.

The directory's root module is [`mirl.opt.vectorise.nest`](../nest.md).

| Module | |
| :--- | :--- |
| [`ahead`](ahead.md) | the lanes of a nest that take turns at what runs after its inner loop, and what they may do ahead of their turns |
| [`apart`](apart.md) | holding the accesses of a nest's lanes apart: whether what one lane makes ahead of an earlier one's write may meet it |
| [`emit`](emit.md) | the vector form of a nest, one level at a time |
| [`lane`](lane.md) | the values of a level of a nest as its parts are emitted (`mirl.opt.vectorise.nest.model.Lanes`) |
| [`model`](model.md) | the records of the nest form (`mirl.opt.vectorise.nest`) |
| [`read`](read.md) | reading a loop as a nest whose outer trips may run in lanes |
| [`turn`](turn.md) | the lanes of a nest taking turns, one level at a time (`mirl.opt.vectorise.nest.ahead`) |
| [`way`](way.md) | how each value of a nest differs from one outer trip to the next |
| [`width`](width.md) | how many outer trips of a nest run side by side |

