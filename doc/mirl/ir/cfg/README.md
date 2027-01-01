[mirl](../../README.md) / [ir](../README.md) / **cfg**

# mirl.ir.cfg

| Module | |
| :--- | :--- |
| [`copy`](copy.md) | copies of blocks: a region of a function's blocks, or its whole body, made in the same function or another through the builder |
| [`dominance`](dominance.md) | dominators, the dominator tree and dominance frontiers over the graph view |
| [`edge`](edge.md) | edges: giving an edge a block of its own, and a set of edges one block to enter through |
| [`failure`](failure.md) | why a graph edit or a copy was refused |
| [`flow`](flow.md) | dataflow over the graph view: the backward solver every liveness reads, and its forward mirror, held sparsely |
| [`frequency`](frequency.md) | how often each node of a graph runs, estimated for each run of its entry |
| [`graph`](graph.md) | the graph view the analyses read: nodes, an entry, and the edges between them |
| [`loops`](loops.md) | natural loops and their nesting over the graph view |
| [`membership`](membership.md) | where a body's values and their uses stand against its loops |
| [`prune`](prune.md) | removal of the blocks no path from the entry reaches |
| [`rounds`](rounds.md) | the nodes a dataflow visits again, in the order rounds over all of them would reach them |
| [`storage`](storage.md) | where the storage of each slot a marker names is begun, the one forward dataflow every reader of `slot.begin` and `slot.end` takes: the storage rule of the verifier and the inliner's copy of a body |
| [`view`](view.md) | the graph view of a function body |

