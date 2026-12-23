# Moves

how a copy or fill of a length the compiler knows is made: in word
accesses, the widest each alignment allows, up to the target's bound, and as
one bulk operation past it

where the build optimises and the target holds the words of a run in one vector
register, the word moves that stay in memory are joined into vector ones after
the slots are promoted (`mirl.opt.pack.MOVES`, [pack](pack.md)), so a word is
what promotion sees and a vector what the machine moves.

the bound is the target's `bulk.moves`, read from its capability row, never
its name. the passes that move aggregates through memory, the aggregate
legalisation and the abi legalisation, ask this one owner, so a copy is made
one way whichever of them makes it. the aggregate legalisation asks it of a
`mem.copy` or `mem.fill` of a constant length the front end made too. a bulk
operation is a `mem.copy` or `mem.fill`: a native instruction, or where the
target has none a loop the bulk legalisation makes in its place
(mirl.legal.bulk). a function that requires constant time takes the same
bound: the loop's count and addresses are formed of the length and the
addresses alone, each access of it states what the operation states, so
the constant-time walk judges a step it cannot place by its statement, and
each access of it in a frame slot states the range of the slot the
operation moved (`mirl.ir.metadata.Extent`), which the stale stack check and
the walk take in place of the offset they do not know. word moves past the
bound grow the walk's cost and the allocator's far faster than the bytes
moved.
