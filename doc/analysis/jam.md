# Loop fusion

Unroll and jam: a loop around one counted loop runs two of its trips at once, with the inner loops of the two fused
into one, so a trip of the fused inner loop does at one value of its stepping parameter what each of the two did

The outer loop's header carries its stepping parameter alone, which steps by one, and holds nothing but a compare of
it below a bound the outer loop does not define (`lt.s` or `lt.u`, the parameter first) and the branch on it, into
the loop where it holds. the block that branch enters, the prefix, is entered from the header alone, takes no
parameter and jumps to the inner loop's header. the inner loop is counted (`mirl.pass.analysis.induction`) with one
latch and no exit but its compare's, since the fused loop would have run the second trip's body ahead of an exit the
first takes, its header carries its stepping parameter alone and holds nothing but its compare and branch, and the outer
loop defines neither its start nor its bound. every other block of the outer loop only jumps on, but that one of
them forms the sum the outer latch passes the header, the parameter plus one. no value of the outer loop is read
after it, and the prefix and the inner body read nothing of the outer loop but its parameter, the inner parameter
and what they define themselves.

A fused trip runs the inner body for the outer parameter k and then for k + 1 at each inner parameter j, where the
loops ran every j for k and then every j for k + 1, and the prefix for k + 1 runs before the inner loop for k. so the
prefix and the inner body hold only plain loads, plain stores (the inner body's alone) and speculatable operations
that touch no memory, and the order they leave reads nothing differently. every store lands at a base the outer loop
does not define, at an offset of the inner parameter, alone or plus a value the outer loop does not define, such
that the stores of two values of j never overlap (`mirl.pass.analysis.memory.Place`): the two trips at one j store the
same bytes and two values of j never do. that holds where no product in the offset wraps and the scale, times the
greatest power of two that divides the step of j, is at least the bytes stored. it holds too where one trip's step, as a
signed number of the address's width, is at least those bytes and the range of j has room for so few trips that the walk
ends before it comes round to its first byte. every other access lies apart from each store (`memory.independent`), or is an
access of the inner body through that store's own address value and no wider than the stride, which reads what the
first trip stored at that j, as it did before, or the loop is entered on a test that the two share no byte. a load
of the second trip may now run, and fault, ahead of a store of the first, as one lane of a vector does ahead of
another. float operations keep their order, so no relaxation is needed.

The test reads the run of bytes each access may touch over every trip of the outer loop, the same for each trip, which
`mirl.transform.reach` finds and forms for this pass and for the lanes of a nest (doc/analysis/vectorise.md): an
access at a base the outer loop does not define, at an offset scaled of the sum of constants and up to three parts,
one each, in any order of the additions: one the inner parameter forms, one the outer parameter forms, each the
parameter itself or a product or left shift of it by a value the outer loop does not define, and one such value
itself, touches the bytes of that offset from the least to the greatest sum, which the start and bound of each
parameter give. any other access at a stack slot or a global touches at most the object's bytes. a part narrower than
an address stands alone in the offset, extended to the address's width, and is a parameter only where it steps by one
and its compare reads it as the extension does, so it never wraps and its extension runs from the extension of its
least value to that of its greatest. the strides between the least and the greatest sum are each parameter's run times
the magnitude of its multiplier, summed in the guard with checks that no product or sum wraps the word, and the guard
enters the unchanged copy where one does, since a count that wrapped reads as a short run. a pair a run is not known
for is refused, and so is one where a run is a whole object the other lies in, which no test tells apart. the runs are
compared as numbers (`mirl.transform.overlap.meets`), so the test is made only where the target's addresses are
numbers, in a block ahead of the outer loop's header that enters the fused loop where no two runs of a pair share a
byte and an unchanged copy of the loop otherwise. the test records what it proved (`mirl.transform.overlap.prove`,
doc/analysis/proofs.md): one claim for each store, the store on one side and each access whose run it was tested
against on the other, in both trips. the runs cover every trip of the fused loop, and the store is recorded apart from
an access only where the run of one of the two is the same on every trip of the loops around the guard, so the rows
after the pass read the fused loop's accesses as apart as the test held them, and fold it as they fold a nest proven
apart statically.

The fused loop is the outer loop itself. its header forms k + 1, the second trip's prefix and inner body are a copy
(`mirl.ir.cfg.copy.region`) reading k + 1 where they read k, the prefix jumps into the copy's prefix and the inner
latch into the copy's inner body, each copy merged into the block before it (`mirl.ir.body.splice`), and the sum the
outer latch passes becomes k + 2. where every edge into the loop passes a constant start and the bound is a constant,
each start no less than the bound or an even distance below it, the fused loop leaves at the bound. otherwise its
header also tests k + 1 against the bound, and where either test fails it enters an unchanged copy of the loop, which
runs the one trip left. a fused trip accesses each stored address twice, which the rows after it fold: common
subexpression elimination merges the copy's addresses with the first trip's, store forwarding gives the second trip's
load the first trip's stored value, and dead store elimination drops the first store.

It costs each nest it fuses a copy of the prefix and the inner body, and a copy of the whole nest where the trip
count is not known to be even or the loop is entered on a test. it reads the function's loops, inductions and memory. it changes which branches the
code takes and how long it takes, so it breaks constant time and every function that requires it is skipped.
