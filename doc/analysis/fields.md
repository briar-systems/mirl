# Field load versioning

The pass is `mirl.opt.fields` (`FIELDS`), which versions each loop it takes. `mirl.opt.fields.shape` reads whether a
loop is one it takes and what its accesses are, `mirl.opt.fields.gain` counts what the test takes out of each trip,
`mirl.opt.fields.guard` judges whether the test is worth it and forms the values the guard compares, and the pass
module makes the guard and the copy and moves the loads the guard proved.

loop versioning on the records a loop reads its pointers, bound and fields from: a loop that stores through a buffer
it reaches through a record, or into a record, and reloads what the record holds on every trip, since a store might
land in it, is entered on a test that the bytes its stores reach share none with the bytes it reads that way, and the
guard records what it proved, so the rows after it hold those values in registers

a loop is taken where it is the innermost and its header ends in a branch on an unsigned compare of a parameter
stepping by one (`mirl.pass.analysis.induction`) below a bound, into a block of the loop only the header enters and
out of the loop, and every edge into the header from outside passes the parameter one start. what the guard forms is
a value the loop does not define, a plain public load at an address the guard forms of a value the loop does not
define, or an operation that may run anywhere over such values, followed DEPTH deep. the bound's loads stand in the
header. any other load the guard forms stands in the header, or past it where every trip runs it before it leaves
the loop or comes back to the header, with nothing ahead of it on the way, the header's instructions included, that
writes or traps but a plain read that may only fault (`mirl.opt.instance.past`), so the guard runs it only where
the first trip would have.

the guard reads every address as a number of one word, as wide as an address of the space the address is in
(`mirl.target.layout.address_bits`), never at the stepping parameter's width, and the loop is not taken where the
accesses its runs are formed of lie in spaces of two widths. every instruction of the loop that writes memory is a
plain store of a stated size outside the header. a store at an address the loop defines moves: its address splits,
at the word's width through sums, differences, and products and left shifts by constants, into the stepping parameter
times a positive stride, terms the guard forms each times a constant, and a constant, all added to a root the guard
forms. a stepping parameter narrower than the word stands in an address only zero extended, as the loop's unsigned
compare reads it, and one wider than the word moves no access. a store at an address the loop does not define is
fixed, on a record whose root is that address less a constant. the loads at an address the loop does not define that
a store may touch (`mirl.pass.analysis.memory.alias`) are of three kinds: a load of a fixed store's own record, which
stays in the loop, a field of a record no fixed store has and no loop around defines the root of, and a held load,
one the guard forms a run from whose root a loop around defines. no run is formed from a load of a fixed store's own
record. the loads the loop moves that may touch a fixed store are near, each split as a moving store is, so the
guard runs them too. a loop is taken where its test frees an access (below), no value of it is read after it, and the
pairs it tests cost no more than GROWTH allows. two places the call already holds apart (`memory.owned`, a place inside a `mut` or `ref` parameter's
bytes) need no test.

a test buys only the accesses it takes out of a trip, and a loop it frees none of is left alone. what may touch an
access is not all that holds it in the loop, so each is asked about:

- a field leaves where it may run ahead of the loop: where the first trip runs it ahead of any write or other trap, or
  where its bytes are readable there whatever the trip does (`memory.contained_at`). a field read in an arm of the
  loop, or past a store that may fault, stays. a load a run is formed from leaves, as the guard ran it.
- a load of a fixed store's own record leaves on the same terms where a store the loop moves is all that may write its
  bytes, or the store that writes them writes exactly them, so carrying holds them (doc/analysis/carry.md).
- a fixed store leaves for the exits where carrying would take it there once the accesses the test covers are held
  apart (`mirl.opt.leave`). a position a scan keeps in memory and stops ahead of storing, as
  `for (p.pos < p.len) { if (p.buf[p.pos] != ' ') { brk; } p.pos = p.pos + 1; }` does, never leaves, whatever the scan
  reads, as the way out through the `brk` would store where the program did not.

a near load stays in the loop whatever it is held apart from, so it is tested only where a fixed store it may touch
leaves, and a near store where a fixed load or store does. held loads count where the test frees something else, as alone
they are not worth a test on every entry of an inner loop. whether a fixed store leaves is asked ahead of rotation,
so the header's own way out counts as the end of a trip, and of the loop as the guard enters it, which surely ends.
unrolling stands between the two passes and may leave a loop carrying cannot show to end, which then keeps its store
where the store's memory is not known to be writable.

the guard stands ahead of the header, entered from every edge into it from outside the loop, in two blocks. the
first forms the bound and enters an unchanged copy of the loop where the trips are fewer than the test is worth. the
second forms every run: a moving access's from its root plus its terms plus the start times the stride plus the
constant up to the same at the bound less one plus its size, the start and bound zero extended to the word where the
parameter is narrower, and a record's from the least to the greatest byte read
or written in it. it enters the copy where two runs share a byte (`mirl.transform.overlap.test`): a moving or fixed
store's against a field's record, the same against a held load's, and a fixed store's record against a near access.
the loop is entered through a block of its own otherwise. the copy is made before any side is written, so it stands
on none.

why it is right: where the guard enters the loop, every store of each trip lands in its run as long as the loads its
address is formed from read what the guard's copies read, since the parameter runs from the start to below the
bound the header read, and a fixed store lands in its record. a narrower parameter never wraps on the way, since it
steps by one from the start while below the bound under an unsigned compare, so its zero extension runs from the
extended start up to the extended bound less one, as the run counts it. those loads read what the guard read as long as no
store landed in their bytes, and each such byte is in a field's or held load's record, or in no store's reach, so no
store did, since its run shares no byte with those records. so by induction over the loop's accesses in order, no
store ever touches a field or a byte the runs are formed from, and no near access touches a fixed record. the guard
records that as proofs (`mirl.transform.overlap.prove`, doc/analysis/proofs.md), the stores on one side and the fields
on the other, then the stores and the held loads, then the fixed stores and their own loads against the near
accesses, under the block the guard enters the loop through, which rotation and unrolling keep ahead of every block
they make of the loop. the loads the runs are formed from then read the guard's copies in the loop, and each field
and held load the loop's first trip runs ahead of any write or other trap is moved to the end of the entering
block, which runs only where the loop runs a trip.

coverage: a field's record is the same on every trip of the loops around the guard, so the per-trip test covers every
pair of trips (`overlap.prove`). a held load's root changes over the trips of a loop around it, so the second proof
is recorded only where the stores' runs do not, and is otherwise a test alone.

it runs ahead of vectorisation, unrolling and rotation, so each sees the loop it entered, and loop invariant code
motion and common subexpression elimination follow it over the functions it changed. carrying, after rotation, keeps
a fixed store's record in a register across the loop where the proofs hold every other access apart from it
(doc/analysis/carry.md). a target whose addresses are not numbers has no test, and the pass does not apply there. the
guard runs on every entry, where the loop may run no trip, so it breaks constant time and every function that
requires it is skipped.
