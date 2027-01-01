[mirl](../../README.md) / [opt](../README.md) / **ifconvert**

# mirl.opt.ifconvert

if-conversion: a branch whose arms only compute values for the block they join becomes a `select` of each value

a block ending in `cbr(c) t, e` whose arms each hold at most ARM instructions and a `br` to one join block, or one
arm doing so whose other side is the join itself, is rewritten: the arms' instructions move ahead of the branch,
and the branch becomes a `br` to the join passing, for each of its parameters, the one value both sides pass or
`select(c, then, else)` of the two, or the and, the or or the exclusive or of the condition with the other value
where one of the two is the condition's truth or its widening and the other a truth (`mirl.opt.truth`), as `&&` and
`||` pass one. the arms are entered from the branch alone, so each parameter one takes is the argument the branch
passes it and is read as that (`settle`), every value they read is then defined above the branch, and the emptied arms
are erased. an arm takes a parameter where a pass gave it one and then moved its other edges away, as jump threading
does past the second test of a clamp.

a pair of loads, one in each arm, becomes one load of the address selected on the condition (`chosen`), as
`n = bit ? node.right : node.left` loads once: the loads are plain and alike, and their addresses are one or lie
within one object at one base, each a member of one aggregate or an element at a constant index below its array's
count, so both are valid to form on either path. each path loads once, from the address it loaded from before, so no
load runs that the program did not make and a fault stays the fault it was. an arm holding a load whose other arm
holds none stays, as converting it would load on a path that did not. the select is of pointers, which a target of
logical addressing does not form, so there a pair converts only where its address is one value.

the rule by which a branch is left alone: an arm holds an instruction, other than such a load, that writes or reads
memory, may trap, has an effect of any kind its row states, is volatile or kept, or is no operation the row states
may run where its result is not needed (`speculatable`), so a side effect or a fault on one arm never runs on the
other path. an arm of more than ARM instructions, not counting one whose results nothing reads, which dead code
removal takes, one entered from elsewhere or passed a value more or less secret than its parameter, two arms that
join different blocks, and a join parameter whose two arguments differ and are no scalar integer, float or pointer
leave it too. a secret is moved and selected as any other value: the pass skips every function that requires
constant time, the only one a secrecy mark binds in (`mirl.ir.module.secret_in`). the ir's typing still holds, so a
select on a secret condition, which gives a secret, is made only for a parameter the join takes as secret.

a branch stays too where the target has no instruction for a select the conversion would leave, as riscv64 has none
without zicond and none for floats, unless a vector loop may take it (`mirl.opt.ifconvert.choice`). the select of a
pair of loads' address is made on every target. and it stays where the arms' instructions and the selects the join
would be left with are together more than the branch is worth (`mirl.opt.ifconvert.choice.count`), as where an arm
only permutes many values, each of which would be a select.

a branch that chooses the address a table dispatch loads what it branches on from stays a branch too, so the jump is
guessed apart after each side (`mirl.opt.ifconvert.dispatch`).

a join the converted branch's `br` now enters alone, other than the entry, is spliced into the block
(`mirl.ir.body.splice`): its parameters read the arguments the `br` passes and its instructions follow the block's,
so a converted loop body is one block, the shape licm, the vectoriser and the unroller read. the `br` runs into the
join on every path and nothing else enters it, so the same instructions run in the same order. a `br` passing the
join one of the join's own parameters, which only a join no path from the entry reaches can be, leaves it.

ahead of that, the stores both arms make last to one address sink into the join where the two arms alone enter it:
the then arm's store moves to the head of the join, storing a new parameter each arm passes its value, and the other
goes. the stores are plain, of one type, which is no handle where the two values differ, since no join takes one for
another (`mirl.ir.type.table.handled`), with the same immediates and records but where they stand, and the last
instruction of each arm that touches memory, may trap or has an effect, so each path still writes what it wrote
before anything after it runs. their address is one value, or in each arm the one result, read by the store alone, of
a movable instruction alike in both whose operands stand above the branch, which moves with the store. a run of
stores matched from the end sinks store by store, in order. this leaves arms of values alone, which convert, and
shortens a branch that stays.

a branch no conversion takes may head a short-circuit chain of compares that test one window together, which joins
into one branch on their and or or (`mirl.opt.ifconvert.chain`, doc/analysis/decisions.md), so the window rule of
algebraic simplification makes them one compare. where the target tests a second comparison under the flags of a
first (`Arithmetic.chained`), a chain of two comparisons joins too.

a ladder converts from the inside out: a conversion that leaves a block with one predecessor retries that
predecessor's branch, whose arm the block may now be, so a branch between a constant and a select ladder already
formed below it converts too, at any depth. an arm's count holds what the conversions below it hoisted into it, so
ARM bounds the whole cascade a head takes from one side, not one level of it. a block that took in its join is
tried again, as the join's own branch is now its own, each such branch held to the same rules.

it costs each block its arms' instructions. it reads the loops where the target has a value it does not choose by an
instruction, and nothing else an analysis gives. it removes a branch and computes both arms on every path, which
changes which code runs, so it is held to no constant-time proof of its own and breaks constant time: every function
that requires it is skipped. a function whose declaration states its branches stay (`FunctionData.branching`, a front
end's `ifconvert("never")`) is skipped too.

The directory's root module is [`mirl.opt.ifconvert`](../ifconvert.md).

| Module | |
| :--- | :--- |
| [`chain`](chain.md) | the joining of a short-circuit chain of two branches into one branch on the and or the or of their conditions, where the two test one window, so the join becomes one compare, or where the target tests a second comparison under the flags of a first and each condition is one comparison (`Arithmetic.chained`), so neither's value is computed |
| [`choice`](choice.md) | what a select costs the target in the place of a branch |
| [`dispatch`](dispatch.md) | the addresses a dispatch loads what it branches on from, which if-conversion leaves to a branch |

