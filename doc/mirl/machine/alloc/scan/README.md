[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / **scan**

# mirl.machine.alloc.scan

the linear scan of one round of the allocator over the live intervals of its virtual form (`mirl.machine.alloc.allocate`
runs the rounds): `run` gives each bundle of virtual registers a location, or reports what the next round's form
must change, the spills and the halves given a value of their own. the scan's parts sit below it: the bundles
(`bundle`), the active and inactive sets (`sets`), the questions asked of a candidate location (`candidate`), the
locations a bundle prefers (`prefer`) and the walk that places every bundle (`place`), all working on the records of
`model`. the design is in doc/machine/scan.md

The directory's root module is [`mirl.machine.alloc.scan`](../scan.md).

| Module | |
| :--- | :--- |
| [`bundle`](bundle.md) | the bundles of a round: virtual registers a tie joins are one bundle, given one location, its segments its members' merged, its weight their weights summed |
| [`candidate`](candidate.md) | the questions the scan asks of a candidate location for a bundle: whether it is of the bundle's classes, free over its interval, held by a value of the location's own, standing against the register constraints of the instructions of its members, and whether it makes the frame save a preserved register |
| [`earn`](earn.md) | whether each preserved register a round uses earns its save: once the round has placed every value and carries none in pieces that it did not already, the values placed in one register are weighed together against the save and the restore the frame makes for it |
| [`model`](model.md) | what one scan works on: the records a round's scan reads and fills, the storage it keeps across rounds, the view of that storage one scan works through (`Scan`), and the questions every part of the scan asks of a bundle (doc/machine/scan.md) |
| [`place`](place.md) | the walk: every bundle in start order given a location, its pin, a preferred one, a free one or one taken by eviction, or else split (doc/machine/scan.md) |
| [`prefer`](prefer.md) | the locations a bundle prefers, ahead of any free one: the one its copies name, the one a bundle of its preference group went to, or one its group claims, and the locations its group is better kept out of (doc/machine/scan.md) |
| [`sets`](sets.md) | the active and inactive sets of the walk: per location, the bundles placed there that are live at the current position and those in a hole, and the heaps that move a bundle between them as the position passes |

