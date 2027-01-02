# Memory analysis

Memory dependence and alias: where an access lands and whether two accesses
may touch the same bytes

An access lands at a base and an offset from it. a base is a stack slot or a
global, the allocation an address is built from through `ptr.add`, a member
address or an element address (`formed`), or else the value the walk back
through them stops at, a root: a parameter or the result of an operation no
rule follows, such as a load. an offset holds one varying term, so the walk
back from `p[i][j]` keeps `j` and stops at the pointer `i` formed, `?p[i]`.
that pointer is the base then (`Base.unknown`), and the accesses past it are
told apart by their offsets from it. the walk goes on past it for the
allocation alone (`Place.allocation`), at no known offset, so an access of
`slot[i][j]` is known to be formed from `slot` and not where in it. the
allocation is the base wherever the base is one. two accesses
through distinct allocations never alias, two through one base
alias when their byte ranges overlap, and every other pair may alias: two of
one allocation from different bases, an
unknown allocation against any other, a root against an allocation it may reach,
since a pointer may point into
a global or an escaped slot, an offset no rule follows or a size the
operation does not state. ahead of all of it, two accesses whose addresses
are in address spaces the target states different memories of
(`mirl.target.capability.Space`) never alias, whatever their bases: a
pointer into a space points into that space's memory. `independent` compares a store and another access across iterations. It uses
distinct storage or a scoped proof covering every pair of trips. `region` keeps
whether a slot is private: no separate root value can reach it on any trip,
but an unknown allocation may still be that slot. a comparison of
offsets on a single trip cannot establish independence.

A pointer offset is a signed byte count, and it is followed at the width of
the pointer in the address's space, the target's, never a fixed one, since
an address the build holds as a number wraps at that width. an address with
no representation in memory, as one into a logical space, is no number and
wraps nowhere: its offset is the position in the object its base is that
the layout of its space gives the members and elements it is formed
through, and it is followed at `POSITION` bits. two positions that differ
modulo two to that width differ, and two of one form are one position, so
what `alias` answers of the offsets it answers of the positions.

A pointer a call's declaration promises fresh (`mirl.ir.function.Fact`) addresses an object of its own, so an
address formed from one the fresh analysis follows (`mirl.pass.analysis.fresh`) has that object as its base
(`Base.fresh`). two fresh objects, or a fresh object and a slot or a symbol, are distinct allocations, and a root
value the analysis holds apart from a fresh object never points into it, so neither pair aliases.

A versioning guard's proof (`mirl.ir.function.Proof`, doc/analysis/proofs.md) holds two accesses apart where each
stands on one of its two sides (`Metadata.proved`) and its entry dominates the blocks of both. the analysis reads the
sides of an access when it forms its places, keeping those of the proofs whose entry dominates the access's block
(`Place.proved`), so `alias` answers from the places alone. the writer of a side answers for the proof covering every
trip of every loop that holds both its entry and the access, so the analysis trusts every side it reads. a promise's
proof, of a parameter its declaration promises apart, names its sides by its root instead: a place whose base is a
value formed from the parameter stands on its first side, and one whose base is a value the fresh analysis holds
apart from the parameter, a slot, a fresh object or a symbol on its second, each place by its own base.

What the call holds of a place's bytes (`owned`) is the one question a pass asks before it tests a place apart from
a loop's other accesses or writes it where the loop may not have: whether the call holds it apart from every other
access, and whether it holds it readable and writable throughout. field load versioning skips the test of a place
held apart (doc/analysis/fields.md), and carrying can move stores to the exits only for a place held writable
or in a live private slot (doc/analysis/carry.md). a place at a constant offset inside the bytes a `mut` or `ref`
parameter's promise lets the whole call reach is held apart, as both promise `apart` of the parameter, and inside a
`mut`'s it is held writable too. nothing else is held.

An access all of whose bytes lie within a `ref` parameter's promised count, or within a global that is fixed
(`mirl.ir.module.fixed`), is fixed (`Place.fixed`): nothing writes them during the call, so a read of them alone
conflicts with no write, through whatever it goes. the offset must be bounded inside the count, or inside the global's
type. past the count the promise says `apart` and no more, as the parameter itself may write there.
value numbering (`mirl.opt.cse`) takes a fixed load of a scalar as a computation of its address, which no write and no
join ends, and `licm` moves one out of a loop that calls.

A slot is private (`Place.private`) where its address never escapes (`mirl.pass.analysis.slots`), or escapes only as
an argument of calls that each keep it within the call (`kept_by_calls`): a call of a function the unit follows whose
argument summary (`arguments.Footprint`, found by `mirl.opt.effects` for the body as it stands) lets that parameter
neither escape the call nor come back in its result. the addresses list a slot's loans once for each parameter of each
callee (`slots.loans`), so a query costs the callees a slot is lent to, however many calls lend it. nothing but the
accesses whose address is formed from a private slot and the calls it is lent to reaches it, and no root value points
into it, so a root's place never aliases one. a root the function was given (`Place.given`), a parameter of its entry,
points into no slot of the function at all, since the caller formed it before any was made, so its place aliases no
escaped slot either. an access that touches memory through no address, as a call, touches
every byte but those of a private slot, and a call lent one names the slot among its places as well (`lend`), so it
meets every access of the slot. an access of an unknown allocation may still be formed from one, and stays a place
that may alias any other.

What is known of the allocation alone is what holds wherever in it the access lands: that another allocation's accesses
are apart from it on every trip, that it is a private slot, and which sides of the promises' proofs it stands on. the
rest needs the offset and is asked of the base: whether two accesses are the same bytes, how far apart they lie, whether
bytes lie inside a slot, a global or a promise (`framed`, `contains`, `writable`, `owned`), the alignment of an address
(`place_align`) and whether nothing writes the bytes during the call (`Place.fixed`). a base no rule followed to an
allocation answers no to each of those.

The bytes at a constant offset inside a slot are readable throughout the call (`framed`),
since the frame holds every slot's storage from entry to return. a place inside a private slot is writable wherever
its storage is the slot's own (`live_from`): at every point a block reaches where no marker ends the slot, and no
marker begins it or one that does dominates the block, so a write there changes no byte any access reads but the
slot's. carrying stores such a place on every exit of a loop it heads (doc/analysis/carry.md).

A marker of where a slot's storage begins or ends (`slot.begin`, `slot.end`) writes its slot through the alloca's
address at no size it states, so it may alias every access of that slot and none of another allocation's: every
pass that orders accesses by this analysis keeps each access of a slot on its side of the slot's markers, and none
moves a load of a slot before its begin or after its end.

An offset is a sum of one value, scaled, and a constant. `alias` compares two
accesses, the same value meaning the same number on both sides. where that
leaves them overlapping or apart by no known amount, the value ranges where
each access runs bound the bytes it may start at (`Place.starts`), and two
accesses whose bytes those bounds keep apart never alias. two accesses that
move by strides lie apart whatever their values where the stride both share
keeps the bytes of one clear of the other's (`moving`, `staggered`), as two
fields of the records of one array do at any two indices. an offset no range
bounds may wrap at the pointer's width, which keeps only the power of two in
that stride. the bounds hold
only what the ranges prove, so an index no range bounds bounds nothing: the
analysis never takes an index to stay within its array.

Even a constant offset may depend on a test: two terms can cancel only after
a range proves a narrow operation does not wrap. dropping `Place.starts`
does not undo that cancellation. `effect_of` finds places at the instruction,
`effect_at` at the block where it would run instead. `covered` asks there of
both accesses, since the earlier one must prove both the bytes and their
alignment. `contained_at` gives the alignment the addresses prove there if
all the bytes lie inside readable globals or promised ranges. `contained`
asks only of steps found without any block's ranges.

Even with the right ranges, the final offset answers only about the bytes.
`alias`, `contains`, `framed` and `owned` do not justify a new access through
an arbitrary pointer to those bytes. For example, adding `-x` to `p` and then
adding `x` reaches `p` but may go outside the address space on the way
(doc/ir.md). `Place.address` retains the actual pointer. For speculation
`spans` and `moved` record the steps of `reach` before cancellation, then
bound each displacement and each prefix from the root, including a symbol's
own addend. `contained` and `contained_at` require those pointers as well as
the bytes to be in range. `covers` and `covered` may instead use a prior
access: a shared pointer needs no new proof, and addresses between it and
the earlier bytes are in the address space. Only bytes actually covered by
the prior access may be read on that proof.

What an instruction does to memory is read from its opcode row alone: the row
says whether it reads or writes, its operands' roles say which addresses it
goes through and how many bytes, and an operation that touches memory through
no address, such as a call or a fence, touches all of it, but for a call of a
function whose declaration states its effects (`FunctionData.effects`),
which reads and writes only as far as they reach. an ordering
immediate other than relaxed, or a volatile flag, orders the access against
every other. a kept flag makes the write a fixed fact that no pass removes,
narrows, merges or forwards away, and orders it against every other kept
write and nothing more. an inline assembly item states the same record from
what its block declares: a place for each of its memory operands, reached
through the address the operand binds and of no size it states, read or
written as the operand's role says, and anywhere when the block declares it
touches memory beyond them. `conflicts` orders it as it does any other
instruction without change, and compares every pair of places, so the pairs
of two instructions are bounded by the product of their places: at most two
for an opcode row, and at most `assembly.MOST_OPERANDS` for a block, which
binds no more operands. a target op states the record from what it declares:
it reads or writes memory at least as its op's row asks of it
(`mirl.target.capability.row_declaration`), which the verifier holds it to,
anywhere, since which of its operands address memory is its target's
catalog's to say and no pass reads the catalog, and never ordered. its opcode
row writes, so no pass removes, merges or moves it, and the record only orders
the accesses around it: a row that orders accesses, or does more than it
accesses, is declared reading and writing, which holds every access in place.

## Whole-slot overwrites

`mirl.pass.analysis.overwrite.producer` asks about one loop of the body,
using its memory and induction analyses at the same revision. A result
proves that from the end of `entry`, the unconditional preheader, to any
normal exit, `fields` writes each byte of `slot` once and nothing else in
the loop accesses it. It does not say what may read the slot before that
edge or whether the loop's other effects or traps can be reordered.

The header tests `index` against a positive constant before each trip. The
counter starts at zero and advances by one up to the bound, which fits in
both signed and unsigned order. The continuing edge runs straight back to
the test along single-predecessor unconditional jumps through one or more
plain scalar stores, recorded in execution order. Each store's affine byte
offset must be `index * stride + offset`, with a common positive `stride`,
a nonnegative `offset`, and a full scalar size matching the stored type.
Sorted by `offset`, the fields must partition `[0, stride)` with no overlap
and no gap. The product of the trip count and `stride`, computed wide, must
equal the allocation size and fit a signed address displacement. A range of
possible addresses alone would not prove that every byte was written.

The allocation is outside the loop, never escapes and has no kept,
volatile or secret-offset access. The proof checks the header as well as
the trip for lifetime markers, other writes, ordered effects and reads
that might reach the slot. It changes neither the body nor any access's
`Extent`: each dynamic store still writes only its own bytes.

Dead store elimination stops backward liveness for that slot only on the
edge out of `entry`. The back edge still carries liveness from later reads
to the producer store. Reads in the preheader and on paths around it still
keep earlier writes live. Only writes already eligible for removal by DSE
can go, and DSE still skips constant-time functions.
