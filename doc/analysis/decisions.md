# Decisions

A decision is the answer the facts at a point give to an integer compare: holds, fails, or open. The range analysis (`mirl.pass.analysis.range`) gives it through `compared`, and every pass that removes a compare or a branch by what it knows asks there rather than reading facts of its own. This document is the contract between that query and its readers. Where it and the code disagree, one of them is wrong.

## The point

A decision is asked at a block, of a compare its instructions make, or on an edge, of a compare the edge's target makes of values the edge passes. The facts at a block hold for every execution that reaches it. The facts on an edge are those of its source block and the test that takes the edge, so they hold for every execution that takes it.

## The facts

Two kinds, both read where the point stands:

- **ranges.** The range of each operand where the point reads it, read signed for a signed compare and unsigned otherwise (equality reads alike in both). Two ranges leave possible the orderings some pair of their values takes.
- **tests of the same two values.** Each two-way branch whose edge dominates the point, and the edge itself on an edge, that compares the same two operands (in either order), a constant being the same as any other of its number, states the orderings its arm allows. A test of the other signedness states only whether the two are equal: a relation without equality states that they differ, and one that is equality alone states that they are equal.

The orderings the facts leave possible are the meet of all of them. The compare holds where every possible ordering meets its relation and fails where none does. Two operands that are one value are equal.

## The ranges the decision reads

These are facts of the range analysis that the decisions lean on. Each is sound alone.

- **an argument on its edge.** A value an edge passes is narrowed by the test that takes the edge, as a loop's latch bounds the argument it passes back.
- **a back edge's bound.** Every value a back edge passes lies within what its tests state of it, whatever defines the value. The walk of what the edge passes (`sources`) meets each value it finds with that bound, and leaves out a value that lies wholly outside it, which never reaches the header by that edge. Where the bound is not the full width, the walk is given a share of the query's steps (`SHARE`), and the bound stands for the edge where the share runs out.
- **induction with widening.** A loop header's parameter whose back edges are no steps of it is counted assuming a range: first what the entry and the arguments that do not read it again give, then that range widened, on each side a count passed it, to the least or greatest number read signed. A count within its assumption is the range, since by induction on the trips no value leaves it. This bounds a bisection's two bounds, each moved to a value read from both.
- **a count from below zero.** A parameter that starts at numbers read signed below zero and counts up under a signed bound keeps a wrapping range from its least start to that bound.
- **signed operations of numbers that are not negative.** A signed quotient or remainder whose operands are at most 2^(n-1) - 1 gives what the unsigned one gives.
- **sign extensions and signed shifts right.** Each keeps the order of numbers read signed, so it takes the least and the greatest of its operand to those of its result, and the range wraps where the operand may be negative.
- **a slot's address.** An address of a stack slot converted to an integer that holds the whole address is not zero, since a frame places no slot at address zero.

## The readers

- **algebraic simplification** (`mirl.opt.algebraic`) makes a scalar integer compare the facts at its block decide its constant truth, and folding makes a branch on it a jump. A branch whose condition stands above its block has no compare there to decide, as where common subexpression elimination gave a second test the truth of the first, so its condition becomes the constant the facts at the block give that truth. A merge also brings a compare or a branch under the tests of the value it now reads, so common subexpression elimination hands the ones its merges moved to algebraic simplification (`mirl.opt.algebraic.settle`), and no later run has to meet them.
- **jump threading** (`mirl.opt.thread`) moves an edge into a block that only compares and branches, past it to the target the compare takes, where the facts on the edge decide the compare of the values the edge passes. The compare's operands are the block's parameters, members of them, or values that stand above the block. A block that branches on a truth standing above it, with no compare of its own, is passed alike where a branch on that truth takes the edge or dominates its source, as the condition a loop leaves by is where the code after the loop asks it again. The edge's facts go with it past each further such block it decides, so a run of tests it answers is passed in one move. A truth the edge passes, and a compare of a truth or its widening, are left alone, since if-conversion makes the join of truths a front end passes for `&&` and `||` the logic of its compares.

## Neighbours

If-conversion (`mirl.opt.ifconvert`) makes a branch whose arms compute little a select of their values, where the target chooses by an instruction. The target states that in `Arithmetic.select` for integers and pointers, which RISC-V meets only under Zicond, and in a float format's native select or the mask its comparisons leave (`mirl.opt.ifconvert.choice`). Elsewhere a select is a blend through a mask that every pass pays for, so the branch stays, but for three choices that need no blend: one between truths, which is logic of the condition, one between a value and that value a step of one away, which is the sum with the widened condition, and one in an innermost loop whose lanes a vector unit holds, which the vectoriser makes by the lanes' mask. The address of a pair of loads, one in each arm, is chosen on every target, since one load is left of two. Where the target does choose by an instruction, both arms and every select still run on each pass, so the branch stays where they are together more than 12 instructions (`WORTH` in `mirl.opt.ifconvert.choice`, which says what it was measured by). A choice the join takes twice counts once, and one that is logic of the condition not at all.

If-conversion also joins a short-circuit chain (`mirl.opt.ifconvert.chain`): a branch on a compare of one value against a constant that enters a block holding only movable instructions and a branch on another such compare of the same value, the two leaving for one block with the same arguments on the same side, becomes one branch on the and (or the or) of the two. The window rule of algebraic simplification then makes the two one compare of a sum. The join is held to compares that test one window together (`mirl.opt.windows.one`): two windows of the value that meet or overlap, or two of one length a single bit apart. Any other pair would compute both tests on every pass and make no compare, trading a branch the predictor learns for logic it cannot skip, and would hide from the range analysis the test of each alone. `c == 1 || c == 2 || c == 3` joins into `c - 1 <=u 2`.

A target that tests a second comparison under the flags of a first (`Arithmetic.chained`, as AArch64's `ccmp`) computes neither compare's value for their and or or, so there any two compares join too, where the branch's condition is one compare and the second block is one compare alone. The join stops at two: a condition already joined is not one compare. `c != 0 && c != '}'` keeps its two branches on a target without one, and is `cmp`, `ccmp` and one `b.cond` on AArch64.
