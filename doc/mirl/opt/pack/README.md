[mirl](../../README.md) / [opt](../README.md) / **pack**

# mirl.opt.pack

the packing of isomorphic operations of one block into vector operations (doc/analysis/pack.md)

The directory's root module is [`mirl.opt.pack`](../pack.md).

| Module | |
| :--- | :--- |
| [`cost`](cost.md) | whether the target computes a tree packed and its vector form pays |
| [`held`](held.md) | the registers a group holds (doc/analysis/pack.md): its vector form is made at the last root, so what the first lanes read stays alive down to there and what their results go to waits past it, and each value more than the registers hold is stored and loaded again |
| [`late`](late.md) | the instructions between a group's roots that go past the last of them (doc/analysis/pack.md) |
| [`make`](make.md) | the vector form of a group and the erasure of what it stands for |
| [`model`](model.md) | the group a visit takes, its tree and the questions shared by its parts |
| [`order`](order.md) | whether a group's accesses may move to where its vector ones are made |
| [`plan`](plan.md) | the groups that store while they are judged, none made yet (doc/analysis/pack.md) |
| [`seat`](seat.md) | the roots a group of a block may have: its stores and the runs they form, and its long operations |
| [`stall`](stall.md) | whether a vector load of a run would wait for narrower stores still on their way to memory (doc/analysis/pack.md) |
| [`tree`](tree.md) | the tree of nodes read down from a group's stores |

