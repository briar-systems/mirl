[mirl](../README.md) / [structure](README.md) / **pass**

# mirl.structure.pass

the structurizer as a legalisation: it runs where the target declares that
control flow must be structured, and rewrites any graph until its shape is

each round mends the flaws one search of the shape finds, threads every value
the rewrites left short of a use, and asks again, until the graph is
structured. a search finds every loop of a sequence that is left to more
than one block, so loops after one another settle together, and a round costs
the graph, its analyses and its values once however many of them there are.
the tree of regions is then the structure analysis of the function, cached
for the emitter, so it is always read from the graph as it is and no side
table can drift from it.

it keeps every frame access along every path a run takes: it adds no access
to a slot of the function's own frame, drops none and reorders none along any
such path, and every path of its output a run takes is a path of its input.
a dispatch's selector is a parameter of the block it makes, never a slot, and
threading a value passes it through parameters, so neither is an access. a
split copies an access onto the copy of its block, and a path a dispatch adds
that no run takes joins accesses of paths that never meet. so the stale rule,
which asks of every path from the entry, judges the body ahead of it
(`mirl.ct.fresh`), and its verdict stands for the code. for a function that
requires constant time the pass holds the part of this it can check: the
distinct accesses of the frame's slots, those the stale rule reads among
them, are one set before and after it, a copy allowed, and a dropped or a new
one refused.

it keeps constant time. a function that requires it branches on no secret,
so every branch a dispatch replaces is public, every selector is public and
every test of one is a branch on public data, of fixed latency and taken
along public paths only. splitting copies blocks without changing what runs
along any path. a selector replacing a secret branch is itself secret, so a
function that breaks the requirement still shows that it does.

Source: [`src/structure/pass.mach`](../../../src/structure/pass.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STRUCTURIZE` | `Pass` | `Pass{...}` | the pass: it reshapes the graph, and the structure it reads after its last edit answers for the graph it leaves |

