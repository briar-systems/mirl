# Field load versioning

loop versioning on a record's fields: a loop that stores through a buffer and reloads fields of a record on every
trip, since a store might land in the record, is entered on a test that its stores' runs share no byte with the
fields, and the guard records what it proved, so the rows after it hold the fields in registers

a loop is taken where it is the innermost and its header ends in a branch on an unsigned compare of a parameter
stepping by one (`mirl.pass.analysis.induction`) below a bound, into a block of the loop only the header enters and
out of the loop, and every edge into the header from outside passes the parameter one start. the bound is a value
the loop does not define or the result of a plain load of the header at an address it does not define. every
instruction of the loop that writes memory is a plain store outside the header, at that parameter scaled by a
positive stride, plus a constant, from a base that is a value the loop does not define or the result of a plain load
of the header or the block it enters, at an address it does not define. the fields are its plain loads at an address
the loop does not define that a store may touch (`mirl.pass.analysis.memory.alias`), whose root no loop around it
defines either, and there is at least one. the held loads are the loads of the bound and the bases that a store may
touch and that are no field, since a loop around it defines their root, and each load of the bound or a base has one
place of a known size, so the guard can test it. no value of the loop is read after it, and it holds at most GROWTH
instructions.

the guard stands ahead of the header, entered from every edge into it from outside the loop, in two blocks. the
first loads the bound, at the address the loop loads it, and enters an unchanged copy of the loop where the start
is not below it. the second loads the bases, runs each store's run from the base plus the start times the stride
plus the constant up to the base plus the bound less one times the stride plus the constant and the store's size,
and the run of each root the fields are read from, and of each root the held loads are read from, from the least to
the greatest byte read from it. it enters the copy where any store's run shares a byte with any of those runs
(`mirl.transform.overlap.test`), and the loop through a block of its own otherwise. the copy is made before any side is
written, so it stands on none.

why it is right: where the guard enters the loop, the stores of each trip land in their runs as long as the base and
bound loads read what the guard read, since the parameter is the start on the first trip, which the guard found
below the bound, and below the bound the header read on every trip that reaches a store. those loads read what the
guard read as long as no store landed in the bytes they read. each of them is a field, a held load, or one no store
may touch, so no store did, since each landed in its run, which the guard found shares no byte with a field or a
held load. so by induction over the loop's accesses in order, no store of it ever touches a field or the bytes its
runs are formed from, and the guard records that as proofs (`mirl.transform.overlap.prove`, doc/analysis/proofs.md): the
stores on one side and the fields on the other, and the stores and the held loads in a second, under the block the
guard enters the loop through, which rotation and unrolling keep ahead of every block they make of the loop. the
guard loads only what the loop loads on its first trip, the second block only where that trip enters the body, so
it faults only where the loop would have.

coverage: the fields' runs read only their roots, which the loop does not define. a field is claimed only where no
loop around the loop defines its root either, so its run is the same on every trip of the loops around the guard and
the per-trip test covers every pair of trips (`overlap.prove`). a held load's root changes over the trips of a loop
around it, so the second proof is recorded only where the stores' runs do not, and is otherwise a test alone. a loop
with no field is left alone, since its copy would gain nothing.

it runs ahead of vectorisation, unrolling and rotation, so each sees the loop it entered, and loop invariant code
motion and common subexpression elimination follow it over the functions it changed, taking the fields the proof
holds apart out of the loop. a target whose addresses are not numbers has no test, and the pass does not apply
there. the guard runs on every entry, where the loop may run no trip, so it breaks constant time and every function
that requires it is skipped.
