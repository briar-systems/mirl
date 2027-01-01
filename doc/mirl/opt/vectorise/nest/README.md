[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / **nest**

# mirl.opt.vectorise.nest

lanes of a loop around another loop: several outer trips run side by side, each with its own inner loop, which runs as
many trips for each. it takes what no lane of the inner loop can, a float sum among it, as each lane adds in the
source's order

the nest is read (`nest.read`), its lanes chosen (`nest.width`) and each count of them emitted (`nest.emit`), the
widest first, ahead of the nest as it was, which runs the outer trips left over and every one where a test ahead finds
that two accesses may meet.

The directory's root module is [`mirl.opt.vectorise.nest`](../nest.md).

| Module | |
| :--- | :--- |
| [`emit`](emit.md) | the vector form of a nest, one level at a time |
| [`model`](model.md) | the records of the nest form (`mirl.opt.vectorise.nest`) |
| [`read`](read.md) | reading a loop as a nest whose outer trips may run in lanes |
| [`way`](way.md) | how each value of a nest differs from one outer trip to the next |
| [`width`](width.md) | how many outer trips of a nest run side by side |

