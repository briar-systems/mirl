[mirl](../README.md) / [opt](README.md) / **thread**

# mirl.opt.thread

jump threading: an edge into a block whose branch the edge's arguments or its facts decide goes straight to the
target the branch takes for them

a block that holds nothing but a `cbr` on one of its parameters, on a truth that stands above it, or on a compare read
by that `cbr` alone whose operands are its parameters or values that stand above it, decides its branch for an edge
that passes a constant for the parameter, where the other operand is a constant, or whose facts decide the truth or the
compare of what it passes (`range.range_on`, `range.compared`, doc/analysis/decisions.md): the test that takes the
edge, those whose edges dominate its source, and the ranges there. a truth above the block is one an earlier branch
tested, as the condition a loop leaves by is once common subexpression elimination gives it to the test after the loop.
a truth the edge passes, and a compare of a truth or its widening, are decided by constants alone. the tested value
may be a member of an aggregate parameter, taken by an `extract` of the block that only the test reads, and an edge
then decides the branch when the aggregate it passes is made by `insert`s, the last of which into that member inserts
a constant (the result an expanded call built on each of its paths). such an edge is moved to the target the branch
takes, passing the arguments the branch passes there with each of the block's parameters read as the edge's argument
for it. the block keeps its other edges, and goes once no edge enters it. a value the moved edge passes is a
parameter's argument, defined where the edge starts, or one defined above the block, which dominates every block that
enters it. since a target may now be entered without passing the block, a parameter read outside the block is first
passed on: each of the block's targets entered by its edge alone gets a parameter the block passes it, and every
reader the target dominates, a value binding record included, reads that parameter in its place.

the edge may reach the block through forwarders: blocks that hold nothing but a `br`, whose parameters nothing but
that `br` reads, that are not the entry and head no loop. an edge entering a forwarder, directly or through further
forwarders, decides the branch by its own arguments and facts, and is moved straight to the target, each forwarder's
parameters read on the way as the edge's arguments for them. a forwarder keeps its other edges and goes once none
enters it. forwarder bypass (`mirl.opt.bypass`) runs first and leaves only the forwarders it may not take: one holding
a value binding record, one an edge leaving a loop enters, and one entered by a `cbr` whose other edge enters its
target. a chain of parameters through a block that does work is threaded only where every edge into that block passes
one constant, which folding makes that constant first (`mirl.opt.fold`), since moving any other edge past such a block
would copy it.

the target may be such a block too, whose branch the edge decides as well: a run of tests of one value, each of which
the arm of an earlier one answers. the edge is followed past every such block (`follow`), what it passes and its facts
carried along, and moved once, to the last target it reaches, so a run of n tests costs n moves and a compare for each
test an edge passes.

the pass goes in sweeps over the blocks. a sweep decides each block's moves over the body as it stands, editing
nothing, so the dominator tree and the ranges answer for one body through the whole sweep, a range found for one
block's decision standing for the next. a move is recorded as the hops it makes past the blocks it skips. a block's
moves are left to the next sweep where they would skip a block another move of the sweep hoists into or reads a
parameter of from an instruction it hoists, or one that could not pass on what reaches it once the blocks skipped above
it pass theirs on, or where the block they hoist into is one a move skips. the sweep then carries every move out
together: it passes the parameters on, hoists, takes each move's hops again for the arguments it passes, and moves the
edges. the next sweep decides the blocks the moves could have changed: each block they left, passed or entered, what
those reach, the blocks that enter them, and each block left waiting. a block's decision is carried out at most
`TAKES` times, and the pass ends at a sweep that moves no edge.

the rule every moved edge keeps: each block it no longer passes through runs nothing whose effect or result is needed
on its path. the deciding block holds, besides its branch, only the compare the branch reads as its condition and the
`extract` the compare reads, both decided for the edge and read by nothing outside the block or on an edge,
instructions of no stated effect whose results nothing reads (the front end's dead widening of a test), instructions
that touch no memory, never trap and read only values defined above the block (an address the block and the blocks
after it share, which common subexpression elimination left in the block), and slot markers (`slot.begin`, `slot.end`)
no record stands before. before any edge moves, the movable instructions go, in their order, to the end of the block's
immediate dominator, or of the nearest block above it that dominates where every moved edge starts (`hoist`): a moved
edge skips each forwarder it came through as well, so the immediate dominator, where it is such a forwarder, no
longer stands on its path. the climb never passes a block that defines a value they read (`feeds`), so the block it
stops at is dominated by every definition they read, and it dominates every block the block does and every moved
edge, so each of their readers still finds them and they run on more paths with no effect. a forwarder defines
nothing they read, and only forwarders a moved edge came through stand between the immediate dominator and that
block. a block that holds markers
moves only an edge that is the one edge of a `br`, and copies its markers, in their order, to just before that `br`
first (`remark`): the path then runs the same markers once, with no access between their old point and their new one,
as forwarder bypass moves them (`mirl.opt.bypass`, doc/ir.md), and the block keeps them for the edges that stay. an
edge of a `cbr` instead goes to a block of its own (`edge_block`), entered by that edge alone, which runs a copy of the
markers and jumps to the target, since a marker before the `cbr` would run on its other edge too. a forwarder holds
only its `br`. no argument of a moved edge is a value defined in a block it skips, and each skipped
block's parameter is either read in that block alone, its value going on in the moved edge's arguments, or passed on
as above. a record a skipped block holds describes no point of the moved edge's path.

the rule by which an edge is left alone: the block holds anything else (a store, a call, a second compare, an
instruction that reads one of its parameters or may trap), its branch passes the member it tests or the compare's
result on an edge, a reader of one of its parameters outside it stands where no target of the block
entered by its edge alone dominates (as after the targets join again), neither the folder nor the edge's facts decide
the branch for it, the edge leaves a branch other than `br` or `cbr`, or a branch whose other edge already enters
the target, or the block or a forwarder on the way is a loop's header (a predecessor it dominates enters it), since
moving an edge from outside a loop past its header into its body would give the loop a second way in. the compare is
decided by the folder, so any compare it computes on two constants is taken. it copies no instruction but a marker,
and makes no block but an edge's own.

it costs each block a sweep decides its predecessors and those of the forwarders before it and the uses of its
parameters, and a block with a parameter a record reads one walk of the function's records. it reads the dominator
tree. it moves edges, which changes which branches a function takes, so it breaks constant time and every function
that requires it is skipped.

Source: [`src/opt/thread.mach`](../../../src/opt/thread.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `THREAD` | `Pass` | `Pass{...}` | the pass: it moves edges |

