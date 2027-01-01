[mirl](../README.md) / [opt](README.md) / **defer**

# mirl.opt.defer

load deferral: a load only one way out of a branch reads runs on that way alone

a program that copies a record out of memory and reads some of its fields on one arm of a branch loads every field
ahead of the branch, once the copy is split into its fields and those are promoted. a path that takes the other arm
then runs loads it never reads. this pass moves each such load to the head of its arm, as doc/ir.md 6.1 lets it: a
program may lose the fault of a value it never used, and gains none.

the arm of a load of block `b` is the block that dominates every read of its result and runs for the fewest entries
of `b`: the nearest common dominator of the reads, taken out of each loop that does not hold `b` to the block ahead
of it, so the load never moves into a loop. the load moves where

- it is plain: neither atomic, volatile nor kept, and no handle of the target's is its result.
- some path from `b` comes back to `b`, or leaves the function, without passing the arm, so it runs less often. an arm
  a cycle leads back to without passing `b` again, which only an irreducible graph has, is none.
- no instruction between its old place and its arm on any path writes, orders or may touch what it reads
  (`mirl.pass.analysis.memory.invariant_load`): the rest of `b` and every block on a path from `b` to the arm.
- it holds no more values than it frees. it frees its result from its old place to the arm and holds what its address
  is made of instead, so at most one value of those may be none the arm already holds. the steps and products its
  address alone is made of move with it, as leaving them would form in a register an address the load names in its
  memory operand.

an operation that may run anywhere, whose every reader moved, follows by the same rule, as the address several loads
of one record step from does. the blocks are taken in postorder and each from its end, so a load whose result only
moved loads read, as a pointer to the record is, is asked after them. an edge's argument is read where the branch that
passes it stands, so a load a branch passes straight to a join stays ahead of it.

it runs after every row that reads a load where it stands: if-conversion, which converts no arm holding a load but one
of a pair, invariant motion, the vectoriser and the last common subexpression elimination, which merges a load into
one that dominates it. the sinking of address steps follows it (`mirl.opt.sink`) and forms the steps again at the
loads. a variable a moved load was bound to is unavailable where the load no longer stands (`mirl.ir.body.sink`). it
changes which loads a path runs, so every function that requires constant time is skipped.

it costs a walk of the body, the reads of each load's result with the dominators above them, and for each arm of a
block the blocks between the two and their writes.

Source: [`src/opt/defer.mach`](../../../src/opt/defer.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEFER` | `Pass` | `Pass{...}` | the pass: it moves instructions down the dominator tree and changes no edge, operand or value |

