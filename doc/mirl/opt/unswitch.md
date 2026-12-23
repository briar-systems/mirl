[mirl](../README.md) / [opt](README.md) / **unswitch**

# mirl.opt.unswitch

loop unswitching: a loop that branches on a value defined outside it is copied once per way the branch can go, a
branch ahead of the copies chooses the one that runs, and in each copy the branch becomes a jump along its own way

a loop is taken on a `cbr` or a `switch` of its blocks whose deciding operand is a value the loop does not define:
not a constant, which folding decides, not a parameter of one of its blocks or a result of one of their
instructions, and not secret, since the branch ahead of the loop would decide on it where the loop might not. the
branch is neither volatile nor kept. the loop's blocks are copied (`mirl.ir.cfg.copy.region`) once for each way of
the branch past its first, so there is one version of the loop per way, the loop itself taking the first. every
edge that entered the loop's header from outside enters a new block instead, the dispatch, which takes the header's
parameters and ends in the same branch on the same value, with the same cases, its way i entering the header of
version i with the parameters. in version i every branch of the loop's blocks that tests the same value the same
way, the chosen one among them, becomes a jump along its way i, and the blocks the versions no longer reach go.
a value of the loop that code after it reads is read through a new parameter of the one block every exit leaves to,
each version's exit edges passing its own copy (`mirl.transform.region.route`).

why it is right: the deciding value is defined outside the loop and read inside it, so it dominates the header and
stands at every edge into it, and so in the dispatch. it holds one value through every trip of one entry, so every
test of it in that entry goes the way the dispatch went, and the version the dispatch enters runs exactly the
instructions the loop ran, in the same order. a value read after the loop is the one the version that ran passed.
the dispatch's branch is the only work added, and it reads no memory and cannot trap; the ir has no poison, so
deciding on the value where the loop would not have tested it (no trip reaching the test) changes nothing.

the rule that bounds the size: each loop has a budget, GROWTH instructions, that the copies made of it share, and a
loop is taken only where its instructions times the copies it needs fit what is left. the versions share the budget
with every loop they hold, and so do their own versions, so a nest of tests of different values stops when the
budget does whatever the number of tests, and a ladder of tests of one selector against constants, one way left
open after each, costs each step only the part of the loop that step keeps. loops are looked at outer before inner,
so a test of a value two nested loops both leave alone is taken out of the outer one, where it costs one test per
entry of the nest, where the outer loop fits. a loop whose header is the function's entry, one holding a slot
(`alloca`) or an inline assembly item, and one a value of which is read after it while its exits leave to more
than one block, or to one that code outside it enters too, is left alone, as unrolling leaves it
(`mirl.opt.unroll`). so is one holding an op the invocations of a shader run together, as a barrier or a multiply of
cooperative matrices (`together`): the ones that go different ways of the branch would each run its own version's op,
which no longer waits for the others.

it runs after loop invariant code motion, which moves the test of a value the loop does not change out of the loop
so the branch reads a value defined outside it, and ahead of the passes that read a loop's body whole (unroll and
jam, vectorisation, unrolling, rotation), so each sees a version without the branch. folding follows it over the
functions it changed, taking a parameter of a join only one of the branch's ways now enters. it costs each loop it
takes the copies' instructions and their uses, and a function the loops of it asked again after each loop it takes.
it reads the loops (and through them the graph and the dominator tree). the branch ahead of the loop runs on every
entry, where the loop may not have reached its test, so it breaks constant time and every function that requires it
is skipped.

Source: [`src/opt/unswitch.mach`](../../../src/opt/unswitch.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNSWITCH` | `Pass` | `Pass{...}` | the pass: it adds blocks and moves edges |

