[mirl](../README.md) / [opt](README.md) / **bypass**

# mirl.opt.bypass

forwarder bypass: a block that only jumps on is bypassed by the edges that enter it, and a block one `br` alone enters is spliced into it

a forwarder is a block that holds nothing but a `br`, whose parameters nothing but that `br` reads. each edge into
it moves to the block its `br` enters, passing the arguments its `br` passes with each of the forwarder's parameters
read as the edge's argument for it, in whatever order and as often as the `br` passes them. a value the `br` passes
that is no parameter is a constant or is defined above the forwarder, so it is defined where every edge into it
starts. the forwarder goes once no edge enters it. a moved edge skips nothing that runs: the forwarder holds no
instruction but the jump, and the values of its parameters go on in the arguments. the jump's own location goes
with it.

the rule by which a forwarder stays: it is the entry or the entry does not reach it, its `br` enters itself or is
kept or volatile, it or its `br` holds a value binding record or a record reads one of its parameters, so no
description of a variable is dropped, or it stands in a loop's shape that a pass after it reads: it or its target
is a loop's header (a preheader or a latch: licm, the vectoriser and the unroller read them), or an edge leaving a
loop enters it (the unroller takes a loop whose exits leave to a block nothing outside the loop enters).

a block that holds slot markers (`slot.begin`, `slot.end`) and then its `br` becomes a forwarder in one of two ways.
where its `br` is the only edge into its target, the markers move, in their order, to the start of the target
(`sink`): every path through the block enters the target straight after them. otherwise, where every edge into it is
the one edge of a `br` from a block it does not dominate (`lone_ways_in`), the markers move, in their order, to the
end of each predecessor before its `br` (`hoist`). the block is then bypassed as any other. each path through the
block runs the same markers once with nothing between their old point and their new one, so no access crosses a marker
and their alternation on every path is the one the verifier checked (doc/ir.md). where one edge into the block leaves
a `cbr` or a multi-way branch and the target is entered from elsewhere too, a marker appended there would run on its
other edges, so the block keeps its markers and stays. the pass runs in a function that requires constant time as in
any other: the events each path runs are the same, in the same order, so the stale stack check
(`mirl.pass.analysis.slots`) and the frame's storage dataflow read the same on every path. an edge stays where it
leaves an instruction other than `br` or `cbr`, or a `cbr` whose other edge already enters the target, or where it
leaves a `cbr`, the `br` passes arguments and the target is entered from elsewhere: the forwarder is then where that
path gives the target's parameters their values, which an edge of a conditional branch into a block it does not alone
enter has no place for (the back end would make the block again), and a chain of tests becomes a multi-way branch only
while each case enters a block of its own (`mirl.opt.switch`).

a block one `br` alone enters is spliced into it (`body.splice`): its instructions take the `br`'s place and every
use of its parameters reads the argument the `br` passes, so a block and the one it alone continues are one block,
as every pass and the back end's selection and stages after allocation read within one block. the `br` stays where
it is kept or volatile, enters its own block or the entry, or passes a parameter of the block it enters, and where
either block stands in a loop: the loop passes after the bypass read a loop's blocks as the front end and the
earlier passes shaped them, and a splice inside one moves where the unroller and the rotation put the test and the
copies on the back edge, as a matrix product's latch then swaps two registers on every trip. outside every loop no
such shape is read, and every edge leaving a loop still leaves it to the same block.

it costs each forwarder its predecessors and the uses of its parameters, and each splice the uses of the spliced
block's parameters. it reads the loops as they were when it
began: a bypass moves no edge into a header, and an edge leaving a loop leaves it to the same block as
before, so every loop it read keeps its header, its latches and the blocks its exits leave to. it adds no branch and
decides none, so it keeps constant time.

Source: [`src/opt/bypass.mach`](../../../src/opt/bypass.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BYPASS` | `Pass` | `Pass{...}` | the pass: it moves edges and removes blocks |

