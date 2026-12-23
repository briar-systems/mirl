[mirl](../README.md) / [opt](README.md) / **rotate**

# mirl.opt.rotate

loop rotation: a loop that tests at its top tests once ahead of it, as a guard, and again at its bottom, so the
block every trip begins with is the body and not the test

a loop is taken when it has one latch, its header is not the function's entry, the header ends in a `cbr` with one
edge to a block of the loop (the body's first block, which the header alone enters, by that one edge) and one to a
block outside it, and every other instruction of the header is plain (not volatile, not kept) and either speculatable
or a load, which reads memory and writes none (so no slot, marker, call or inline assembly item), at most SIZE of
them. every reader of a value the header defines, its parameters and its results, a value binding record included,
stands in the header, in a block the body's first block dominates, in one the outside target dominates, or below a
join, and where one stands below the outside target every edge into it other than the header's leaves a block the
body's first block dominates.
a join is a block the header immediately dominates where paths out of the loop meet, as where a `brk` and the test's
own exit both go on, and every edge into it leaves a block the body's first block, the outside target or another
join dominates. the pass reads all of this off the loops and the dominator tree before it changes anything, and a
loop that fails any of it is left exactly as it is.

the header is copied as a new block, the guard, and every edge that entered the header from outside the loop enters
the guard instead, with its arguments: the guard's parameters take the entry values and its test reads them. the
guard's edge into the body gets a block of its own, the preheader, which only jumps on. the header stays where it
was as the loop's bottom test: the old latch still enters it with the next values, and its edge into the body gets a
block of its own as well, the new latch, which only jumps on. the body's first block gets a parameter for each value
of the header a reader past the test reads, the preheader passing the guard's copy and the latch the bottom test's
own, and those readers read the parameter. each of the two edges into the body passes values to its parameters, and
an edge of a `cbr` into a block another edge enters too has no place for them (`mirl.opt.bypass`), so each enters
through a block of its own. a value read past the outside target is passed the same way into a parameter of that
target: the guard passes its copy, the bottom test its own and every other edge the body's parameter. each join a
value is read at or below gets a parameter for it, and every edge into the join passes what stands in for the value
where the edge starts: the body's parameter, the outside target's, or another join's. an edge into a join that leaves
a branch other than a lone `br` first gets a block of its own, for the same reason, and the loop is looked at again
over the new graph.

why it is right: every run of the header's code becomes exactly one run of a copy of it at the same point of the
trace, the guard on entry and the bottom test after each trip, with the same operands, so no instruction runs more
or fewer times or in another order, and the loop runs the trips it ran: none when the entry values fail the test.
a load among the copies reads the memory it read, at the same point and no more often, and faults where it faulted,
so a test that reads a length or a bound from memory rotates as one of values does. the copy changes nothing but the
code's size, which SIZE bounds: a `for` test joined by `&&` or `||` is cut into blocks of one compare each, so a
header holds one compare and the few loads, offsets and widenings of its two sides, and eight admits every such test
while a header past it is doing work a guard would copy for nothing.

what it gives the passes after it: a preheader the guard dominates and the one block that enters the loop, a single
latch that only jumps to the header, after the bottom test, and the body's first block as the loop's header, which
runs on every entry before anything else of the loop. licm moves a load or an operation that may trap only out of a loop's header, so it now reaches
the body. a loop whose body is its header already, and a loop entered at the function's entry, stay as they are,
and each header is taken once, so the pass ends.

it runs after vectorisation and unrolling, which read a loop tested at its top (the vectoriser a header holding only
the compare, the unroller an exit block no edge from outside the loop enters), with loop invariant code motion as
its follow-up over the functions it changed. it costs each loop it takes the header's instructions and the uses of
their values, and a scan of the function's records where one of them has a record. it reads the loops and the
dominator tree once a round, not once a loop: rotating a loop changes what they say only of its header, which no
longer dominates the paths out of the loop, of the two targets of its test and its joins, whose predecessors change,
and of the blocks it makes. every other block keeps its dominators and its loops, since each path through the new
graph is a path of the old one with the guard in the header's place on entry and the new blocks between. so the
loops of a round are taken innermost first over one reading, pinned in the cache for the round (`cache.pin`), a loop
that meets none of those blocks decided as it would be over a fresh one, and a loop that meets any is left to the
next round, which reads them again, brought up to date from the edges the round changed. the first
loop a round looks at meets none, so every round takes one. the guard branches on the value the header's first test branched on, and the bottom test on the
values every later test did, so the code branches on the same values in the same order and on no other: it keeps
constant time.

Source: [`src/opt/rotate.mach`](../../../src/opt/rotate.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ROTATE` | `Pass` | `Pass{...}` | the pass: it adds blocks and moves edges |

