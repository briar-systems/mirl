# Loop vectorization

Vectorisation: a counted innermost loop over arrays becomes, where a runtime test admits it, one copy or fill of
the bytes it moves, a loop reducing flags by the byte, or a loop over vectors of the lanes the build's units hold
followed by the loop for the rest

A loop is taken when it is counted (`mirl.pass.analysis.induction`) by a compare of its stepping parameter itself,
stepping by one, against a bound it does not define, staying while `iv < bound`, `iv <= bound` or `iv != bound`
(signed or unsigned), its header holding only that compare and its branch, and its other blocks a chain the trip runs
straight through, the last the latch, holding only exits, the step and accesses through element addresses
`ptr.index(base, index)` of a base the loop does not define, each element of the access's own size, and the integer
operations that compute their indices. the step is read by the branch back and otherwise only to compute indices (`a[i
+ 1]` sharing the step `i + 1`), so no lane of it is needed. nothing volatile or kept takes part. a function that
states `vectorise(never)` is left alone. a secret takes part as any other value, its secrecy kept on every vector made
of it and every access made in a scalar one's place stating what that one stated.

A test of a sum, `iv + 1 < n` of a stencil or `iv + 4 <= 1024` of a window, is a test of the stepping parameter itself
by the time the pass reads it: `mirl.opt.recount` moves the constant to the bound ahead of the loop, and makes a closed
test strict where its bound is not the last number of its order. where that stays open, `iv <= n` for any `n`, the
vectors run up to `n + 1` (`access.settle`) and the header is always entered after them, by the test it had. so where
`n` is the last number, whose loop never ends by its test, the trips up to the first number run as vectors and the
header goes on from there.

An index is affine in the stepping parameter: the latch computes it from the stepping parameter, constants and
values the loop does not define by sums, differences, products by a constant and shifts by a constant, each of the
stepping parameter's type, so it is `stride * iv + rest`, `rest` the same on every trip. the stride is in elements.
a stride of one walks the array one element a trip. the pass computes `rest` once, ahead of the outermost loop
entered by one edge that defines neither the base nor any term of `rest`. each access adds it to the stepping
parameter at the index's width, then forms `ptr.index` from the original base and the complete index (`access.element`).
for `p[i - start]` the first index is zero, but `p - start` need not even be in the address space. nor may a stream
in general use another's address plus their wrapped difference as a signed displacement. a stride of any other number
needs a strided or gathering access, which the ir does not state, so the loop is left alone.

Packed flags (`flags`) are a separate form before the stream test. a loop staying while `iv < bound` or
`iv <= bound` unsigned may read one byte at `iv >> 3` and test its bit `iv & 7`. after if-conversion each
accumulator must count or exclusive-or an index field on the same bits, all set or all clear. the trip has no
other access or early exit. the byte load stays in place, with its address and flags. only the values passed
back to the header change, so an empty loop loads nothing and a store after the loop still follows the last load
even where it writes into the same array.

The first bit in the byte is `offset = iv & 7`, the byte's base `iv - offset`. from that base the bound is
`left = bound - base` bits away. the first position past the live bits is `min(left, 8)` for a strict test and
`min(left, 7) + 1` for a closed one, always between `offset + 1` and eight. invert the byte for clear flags,
then intersect it with `255 << offset` and `255 >> (8 - past)`, even when both ends fall in the same byte.
the header takes `base + past`, either the first excluded index or the next byte boundary. only at a closed
maximum does it wrap, to zero, where the original test continues the loop. a known aligned start needs no
lower mask or adjustment of the base.

The population is counted in pairs, then in fours, then over the byte. the low bit of each count is the parity of
its group. where only indices are reduced, exclusive ors compute those parities alone. the aligned base contributes
to the exclusive or once for odd byte parity and not at all for even. its low three bits are clear. bit zero of the
result is the parity of the odd positions, bit one that of the second pair in each four, and bit two that of the
upper four. these are folds of the byte, the pair counts and the counts in fours, with no table access.

An index field may shift the index left by a constant `k` below the width and combine it with a constant below
`2^k` by `add`, `or` or `xor`. the fields do not overlap, so all three give the exclusive or. shift
the group's index result at the original width and include the constant only for odd population. truncation and
zero extension distribute over exclusive or, so conversions before and after the shift stay on their own sides of it.

This form takes public values outside constant-time functions, plain accesses and native integer arithmetic. it
compares the word operations, including both masks, field conversions and the target's variable shift and choice
costs, with the scalar trips they replace. a known finite range pays for each byte touched, including both
partial bytes. a dynamic range or a closed maximum is priced by the full byte. this form does not serve a
requirement for vectors.

The trip is the chain of blocks from the header to the latch, each entered by the one edge of the block before it. a
block a `br` runs straight into, a block per statement or one taking an expanded callee's result, is joined into the
block before it first (`straighten`). each block of the chain but the latch may end in an exit: a `cbr` on a
comparison the loop carries, or on an `and`, `or` or `xor` of two such conditions or a `not` of one, whose comparisons
compare lanes of one width (`condition_bits`), whose one edge leaves the loop with no argument (`exit_of`), so the
loop runs at most the trips its count gives (`Counted.early`). the vector loop computes each exit's condition lanewise
after its loads and steps and before its stores, a comparison as its mask and a combination as the same operation of
its operands' masks, which are as wide, and where any lane takes an exit (`any_exit`: the masks or'd and tested once,
a target's `ptest`, `pmovmskb`, `umaxp` or `vredor`) it stores nothing of that vector and continues the scalar loop
from the vector's first trip with the accumulators combined so far, which runs the exiting trip and leaves the loop as
the scalar loop would. so the lanes past the exit are loaded and never used: a global or a parameter promise must
cover every byte each load reads for every trip the count gives, the stream base and each pointer it was formed
through (`memory.spans`). a displacement that brings the load back inside does not justify a base outside. the
stride is one and `rest` a constant. the first index is the sum at the index's width, so a negative constant may
cancel the start. from that index the whole run must fit without wrapping, in elements and in bytes
(`levels.load_bytes`).

Where the trip count is not fixed, `levels.load_extent` asks for the range of the limit on the one edge entering
the loop (`range.range_on`). from a constant nonnegative start it covers up to the greatest possible limit,
including that element only for a closed test. the exclusive end must stay below the sign bit. for `iv != limit`
even the least limit must be at least the start, or the index could wrap through zero. this interval proves
readability only. the entry test, full vectors and scalar tail still use the actual limit.

A variable the loop binds has no one value while a vector of trips runs, and its records stand in the scalar loop.
so the code that enters the vectors, the copy or the fill binds each such variable `unavailable`, the scalar loop's
own records bind it again where that loop runs, and code that passes the scalar loop by binds what the header's
records would have at its last test (`mirl.opt.vectorise.bound`).

The stepping parameter is as wide as the address (`shape.pointer_wide`). as numbers modulo that width, the
addresses at trip `t` are `base + (t + rest) * size`. two streams of one size therefore lie the same bytes apart
on every trip, even where an index sum wraps. this equality of differences lets a guard omit common terms. it
does not give the pass a pointer at any partial sum.

A vector trip makes every load of its lanes, then every store in the order the trip makes them, each for all its
lanes at once, so what one lane does may come before what an earlier trip did. two loads never mind it. every other
pair of accesses, a load and a store or two stores, is settled (`mirl.opt.vectorise.pairs`): called the first and
the second in the order the vector trip makes them, the vectors give what the trips gave unless the second lies past
the first by one byte up to the vector's bytes less one, where a lane of the first would run before the store of an
earlier trip it must follow. where the trip itself makes the store before the load, as `d[i] = a[i]; s = s + b[i]`
does, a load of the very element its trip stored is out of order too, so the second must not lie below the first by
less than an element either (`Pair.back`). a loop of several stores is one of more pairs and nothing else.

A load whose entire run lies in a fixed global is apart from every store, for a copy as for a pair of lane streams
(`levels.fixed_loads`). the exact trip span gives the byte interval as for a speculative load, but a cover of a
variable limit does not count. `memory.fixed_span` checks the address chain and all those bytes without any block's
ranges, on the same root the original access named. neither the root alone nor bounds for one trip suffice.

What is known of two streams before the loop runs decides their overlap without a test: two streams in distinct
objects (`mirl.pass.analysis.memory.independent`: two slots, or two globals that nothing elsewhere may stand for) never
share an element, and two of one base whose indices differ by a constant lie that many elements
apart on every trip, a stream against itself at the same index none, where a lane reads its element before the
same lane writes it, as the trip did. only a pair neither settles gets a test on its addresses, and the loop is
left alone where more than a fixed number do (`TESTS`). two streams of elements of one size are tested for their
distance, at the bytes of the widest level's vector, which settles every narrower one. two of different sizes walk
apart at paces of their own, so no one distance tells: the test reads whether the bytes each touches over the whole
loop share one (`mirl.transform.overlap.paced`), ahead of the outermost loop that defines none of their bases and
terms, the start and the bound, and where it passes the two lie apart on every two trips. a test of a distance reads
each base as an integer (`ptrtoint`) plus the size times the constant and the terms the other index does not share.
a test of ranges instead uses each complete starting index. neither forms a pointer, since even the first trip's
address need not be valid where no trip runs. the test stands ahead of the outermost loop that fixes its operands,
including the count for a copy, so a nest need not test again on every entry of its inner loop.

A copy loop loads one element of a source and stores the bytes it read, each operation between leaving them as they are
(`unmoved`: a declassification, and the zero extension of an `i1` to a byte), to the same element of a destination.
a fill loop stores one value the loop does not define whose bytes are all one byte: any byte, an `i1`, whose byte is
its zero extension, or a constant integer or float whose encoding is as wide as its type's size and is one byte repeated (a float zero among them), so that its
store writes that byte to every byte of the element in any byte order. ahead of the header the loop is entered through
new blocks: where the loop runs at least one trip (its own compare of the start against the bound), a copy of `trip *
size` bytes from the start of the source to the start of the destination, or a fill of them, stands for the loop,
unless the destination lies past the source by between one byte and the length less one, where the forward element
loop would read an element an earlier trip wrote and so differs from a copy. after it the header is entered with the
bound as its stepping parameter, so the loop runs no trip and every reader after it reads what it read before.
otherwise the header is entered as before. where the start and the bound are constants that run a trip and no test of the
arrays is made, nothing else enters the header, so the code goes from the copy or fill straight to where the loop leaves
and the loop goes (`bound.go_on`), as a vector loop of known trips does. a scalar loop left behind there would run no
trip and still read as an access of its arrays at an offset that moves, which keeps a slot in memory. a copy is stated `ascending` (`mirl.ir.metadata.Flags`): with the
destination at or below the source, or apart from it, an upward copy gives what the loop gave. a fill over a run whose
start and bound are constants states its length as the constant they make, so it is a fill of a known length to the
bulk legalisation, and so is a copy on a target that states no copy instruction. on one that does, a copy's length
stays the product the code makes, so it stays a packed loop until mirl#751 settles how a large copy moves. how the
bytes move is the bulk legalisation's.

A lanewise loop loads elements of its streams, computes operations of the latch over them and values the loop does not
define, and stores one element to each of any number of streams. each operation gives each lane from the same lane of
its operands, never traps and reads no memory: one of one to three operands the opcode table states lanewise
(`mirl.ir.opcode.row.lanewise`, which the packer reads too), a conversion keeping each lane's value (a
zero or sign extension, an integer's conversion to a float), a narrowing that need not (a truncation, the rounding of
a float to a narrower one, a float's saturating conversion to an integer), a declassification, a comparison or a
combination of two, whose condition only a select, an extension or an exit reads (`reads_mask`), or a select. a
condition stands as its mask, all ones in each lane where it holds and zero where it does not, taken to the lanes of
its reader by a sign extension or a truncation (`fitted`), which either keeps. a select is formed as `e ^ ((e ^ t) &
m)` of the two it chooses between and the mask, or as an `and` of the one with the mask or its complement where the
other is zero (`picked`), over the integers of their encodings where they are floats, and a target states its own
blends as patterns of it. an extension of a condition is its mask, or the mask's low bit for a zero extension
(`spread`), and a sum of zero extended conditions subtracts the mask itself (`tallied`). a loop that loads nothing and
stores a value it does not define that no fill writes is one too: each vector stores the splat of that value, every
lane the bytes a trip stored.

An `i1` in memory is a byte that holds 0 or 1, and a load from any other byte is undefined (section 2.1 of
[the language](../ir.md)). so a lane holds a loaded `i1`, a splat of one and what is stored as one as that byte
(`held_of`), on a target with registers for masks and on one without, and the loop's accesses are of bytes. its zero
extension is the byte extended, and to a byte the vector loaded (`converted`). `and`, `or` and `xor` of two are those
of the bytes, and a `not` is an exclusive or with 1, each again a byte of 0 or 1 (`bitwise`). a reader that needs every
bit of the lane, a select, a sign extension or a sum under the `i1`, reads the mask of it: zero compared below the byte
(`mask_by`). only what a comparison of the loop gives stands as its mask from the start. a signed comparison of two
`i1`s, whose 1 is minus one, and an accumulator of one have no form of bytes here, and such a loop is left alone.

Every vector of the loop holds the trip's lanes, one lane per trip: the most lanes of the loop's narrowest lane type the
function's code holds on its widest unit (`mirl.target.vector.split_for`), a power of two of at least two, halved until
every step the vector loop forms is computed packed and a vector trip costs less than the scalar trips it replaces, and
then for as long as half the lanes cost less for each lane (`choose`). so a widening makes the vector holding sixteen
bytes the pieces holding sixteen lanes of the wider type, a narrowing makes such pieces one vector again, or the loop
takes fewer lanes a trip where the cuts and joins of the pieces cost more than they save. each step is asked as the
vector legalisation takes it for the same function on the same basis, after the served check's verdict, so nothing the
pass forms is split back into scalar operations (`served_step`): over the runs of its widest lane type, of two as wide
the one of shorter pieces, each a whole piece of its result, or for a narrowing a part of one that a build of lanes as
wide as the part, or one shuffle of two parts, puts together packed (`mirl.legal.vector.lanes.joined`), each operand's
run cut by a packed shuffle from a wider piece holding it, and a unit computing the operation at its lane types holding
the run of each (`mirl.target.vector.packed`, `holds_for`), by any row it states. what the sequence behind a row takes
refuses no step by itself, it is the step's price (`mirl.opt.vectorise.price`, below). a shift by a count the loop does
not define is asked as the form that shifts every lane by one count, and as any shift where no row states the form. each
splat of a value the loop does not define, each accumulator's reduction and every stream's vector held in pieces are
asked the same way. a conversion no unit computes at its run goes through a wider integer (`route`): an extension of an
extension of one kind is that extension, and a float conversion of a value-keeping extension gives what the conversion
gives. a truncation no unit computes at its run goes through half its width at a time (`narrow`), but not over registers
of two lanes, where the steps take each lane more work than the scalar store that narrows it for nothing. an extension
wider than twice whose run no unit packs whole is formed in stages, each doubling the width by the low and high halves
of every piece (`mirl.target.vector.staged_for`), so a vector of bytes widens to quadwords with no lane leaving a
register. a comparison is formed with its mask sign extended to integer lanes as wide as those compared, the language's
mask of all ones and zeros, as the latch states it: the canonical form puts a compare's constant on its right
(`mirl.opt.algebraic`) and runs again over the legal ir, so a comparison exchanged to a form a unit computes would be
exchanged back, and every target states the converse of each comparison it computes instead. an unsigned comparison is
formed as the signed one of its operands with their sign bits flipped by an exclusive or (`compared`), which orders them
the same way, where no unit states it or the two take fewer instructions (`compare_code`).

The target must carry out an access below its type's alignment. a vector starts at its first lane's address, so it
may use the alignment the scalar access states only where that lane reaches the access. the first trip of each
vector reaches the loads before the first exit. a later load, even in that first lane, may be skipped. the exit
mask is tested after the loads and readable bytes promise no alignment, so such a stream takes its alignment from
the address alone (`block_accesses`), including where a slide uses it. stores run only where no lane exits.

A level's vectors start at the loop's start plus a whole number of vectors, so a stream of a base whose alignment is
known (`mirl.pass.analysis.memory.aligned`), indexed by the stepping parameter and a constant from a constant start,
states the alignment its first vector's address holds, at most the vector's size. the overlapping tail vector ends at
the bound and states its element's. that count is the widest level of a chain: after it come the narrower links of the
chain of units the target states for the narrowest lane type (`mirl.target.vector.narrower_for`), the counts that fill
some narrower unit's register, each planned the same way and left out where a step at it is not computed packed, its
trip costs no less than the scalar trips it replaces or a check of its count refuses it. so under avx2 a loop of bytes
runs at 32 lanes and then at 16, and a target stating a wider or a scaled unit adds its count to the chain with no
change here. where a trip runs and the trips round down to a whole number of the narrowest level's vectors are at least
one vector, and no pair of its accesses is out of order at the widest level's vector, each level runs a vector loop from
where the level before it stopped up to the trips its count rounds down to, each lane doing what one trip did, the
values the loop does not define splat to every lane once ahead of it. a level whose count is half the one before it runs
at most one vector, so it has no loop. a static distance that a level's vector would read across leaves that level out
and keeps the narrower ones. then the header is entered with the index the levels reached, so the loop runs the trips
left, fewer than the narrowest level's count. where redoing a trip changes nothing, a loop with no accumulator whose
every loaded stream lies apart from every stored one, known so or tested so over the whole loop, the trips left are
instead one vector of the narrowest level ending at the bound, rewriting what earlier vectors wrote with what they
wrote, and the header is entered at the bound. two stores that meet are redone in their order within the vector, and a
store of a trip it does not redo is one an earlier trip made, which the redone ones follow as they did. with the
destination at or below a source, a vector reads nothing an earlier element wrote that the loop would not have read, and
with it a vector or more above, every element a vector reads was written, if at all, by an earlier vector.

Only the edge that enters a level reaches its splats (`level`). the trips read the vectors made there at that
level's count without passing them back on the loop's edge. the loads, the index ramps and the accumulator steps
stay with the trip. the overlapping tail makes its own splats since it can run even where the narrowest level did not.

What pays is the loop and never one operation of it. a unit's row states the instructions its operation takes packed and
as a scalar (`mirl.target.capability.Operation`), measured as what a loop gains by it. the scalar trip is the sum of the
scalar lengths of its loads, stores and operations (`scalar_trip`), an extension of a load nothing else reads costing
nothing, as the load does it. the vector trip is the sum of the packed lengths over the pieces of every step, the cuts
and joins of its runs, the ramp of a step that reads the stepping parameter, the slides and the test of its exits
(`vector_trip`), a step whose operands are the same each trip costing nothing, as it is made once ahead of the loop. one
function compares two trips, of a level against the scalar loop and of a level against a wider one (`cheaper`): each is
counted for the lanes it does, with the step, the comparison and the branch of the loop itself, which the unroller
shares between two copies of either loop. where the trips are not known no more is counted, as what a level costs ahead
of the loop and after it is spread over the trips. where they are known `choose_fixed` adds it: the constants, the
reductions, the tests and the trips left over. a loop no level pays for stays scalar, and its remark states both prices
of the level that came nearest.

Streams a level loads that walk one array alike (`access.alike`: one base address, stride one, the same terms) lie a
constant number of lanes apart, and those fewer than the level's count apart share most of their elements with the
highest of them, its lead (`slide.carry`). the lead's vector is loaded once a trip and carried to the next as a
parameter of the vector loop, entered with the vector at the lane before the first trip's, and a stream `d` lanes
below the lead takes its vector from the carried and the new one by a slide of `count - d` lanes (form slide). a
stream is slid only where the slide takes the target no more than two instructions and its own load is not proven
aligned to the vector's size, since an aligned load costs less than a slide, and only where every stream of the group is
apart from every stored one (`pairs.unstored`), since a store a trip makes may change what the carried vector holds.
a level with no loop carries nothing. carrying edits only the body the level emits, so it adds no analysis to keep.

Every other header parameter of a lanewise loop must be an accumulator: the latch reads it once, in a lanewise
operation combining it with one other value, whose result only the branch back reads, and the operation regroups
exactly (integer sum, product, and, or, exclusive or) or is a float sum or product in a build that permits float
reassociation (`mirl.ir.relaxation`). without that permission a float sum keeps its order and the loop is left alone.
or the branch back passes a select, by a condition of the latch, between the parameter and its integer sum, or or
exclusive or with one other value, read by nothing else: the trip combines `select(c, v, 0)`, zero being the
operation's identity, which the vector loop forms as `and(v, m)` of the condition's mask at v's lanes, all ones where
c holds and zero where it does not (`accumulated`), so a lane whose condition fails combines the identity and is not
skipped. or the branch back passes a select of the integer parameter and a value the select's comparison, read by
nothing else, orders the parameter against, so the select keeps the greater or the lesser of the two, a maximum or
minimum by the comparison's signedness (`mirl.transform.reduction.extreme_of`). the vector loop keeps it by one
lanewise operation, `smax` and the rest, and reduces the lanes after it by `reduce.smax` and the rest (`extremed`).
where a unit computes only the operation of the other signedness, as sse2 has signed words and unsigned bytes alone,
the vector holds its lanes with their sign bits flipped, so only the trip's value is flipped each trip, and the other
reduction of the flipped lanes, flipped back, is the accumulator's own. where no unit packs either, as quadwords below
avx-512vl, it forms the comparison's mask and the select by it (`compared_extreme`, `picked`), the lanes flipped the
same way where an unsigned comparison is computed packed only as the signed one. a select of a trip that is no
accumulator's is one such operation too (`mirl.opt.vectorise.extreme.extreme_code`), where its condition is the
ordering of the two values it chooses between, or of one of them and what the other holds to a further bound, as
`v < 0 ? 0 : min(v, 255)` is once the first test's branch is threaded past the second. a comparison only such selects
read forms no mask. a float minimum or maximum is left alone: a
select by an ordered comparison keeps the first of two zeros of either sign, and lanes cut the trips apart, so which
zero the lanes would keep is not the loop's. a loop may then store nothing. each level carries a vector of partial
values per accumulator, every lane starting at its reduction's identity (a float sum's negative zero, so a sum of
negative zeros stays negative, and a maximum's least value), and after it the lanes are reduced (`reduce.add` and the
rest, `reduce.fadd.any` for a float sum) and combined with what the accumulator held before the level, which the next
level and at last the header take. an integer sum of a narrower lane extended to the accumulator's width, its
extension read by nothing else, is formed as the unit's widening sums (`ext.sum.u`, `ext.sum.s`) where a unit states
them, directly or through intermediate widths (`sum_route`), so the accumulator holds fewer, wider partial sums, each
the sum of a run of adjacent trips: the lanes are only summed at the end, so how they are grouped changes nothing. a
sum of one under a condition, or of a condition zero extended, a count, is the condition's mask anded to a one at the
compared width and summed the same way (`counted`). an integer sum of products of two lanes extended alike from one
narrower type (`factors_of`), the product read by nothing else, is formed as the unit's widening product sums
(`mul.sum.u`, `mul.sum.s`, `dot_of`) where a unit states them at the accumulator's own lane, never through a narrower
one, whose sum of a run would wrap where the wide sum does not. a run shorter than the narrowest level's vector never
enters a level, so it gives exactly what the loop gave.

A loop no form takes, an outer loop of a nest among them, may still spend most trips doing nothing but test and step:
a search such as a naive substring search, whose trip compares the first byte and steps on where it differs. the pass
extracts a search from such a loop (`search.extract`) and takes the search as any loop. the loop must step a parameter
by one from a constant start while its header tests that parameter plus a constant against a constant bound, below it,
at most it or other than it (`reach_of`), the values it takes on its trips the span, below 2^63 and never wrapping the
sum the test reads. a walk of one trip (`trace`) follows the edges it decides from the header, binding each block's
parameters to what its edge passes (an inner loop's counter to its start) and folding what it knows, through
instructions that write nothing and read memory only by a plain load, to the first test it cannot decide whose
condition differs from trip to trip, a comparison: the search's test. on one of its edges the walk must come back to
the header passing the step and every other parameter itself, deciding every test on the way: a trip taking that edge
does nothing but step. a test whose condition is the same on every trip that the walk cannot decide (an inner loop's
bound against its start) is tried on either edge, and the edge taken is a guard.

From the search's test's other edge the walk goes on, entering a block again where it runs an inner loop's next
trip: each parameter bound to a number it knows keeps it as that number, and every note of the block's values is
hidden at each entry, so a value holds what the latest entry gave it. a walk that would rebind a value something it
bound before still reads stops there. each further test it cannot decide whose condition varies, a comparison, one
of whose edges comes back to the header passing the step and every other parameter itself along edges the walk
decides, joins the search's chain, and the walk goes on along its other edge (`chain`). the chain ends at anything
else, a test whose condition is the same on every trip among them, since a guard there would keep the search from
running where it fails, and every test of it is read as the walk read it where it met it. a trip the search skips
takes the edge back of some test of the chain having passed every test before it, so it does nothing but step
wherever the chain ends, and whichever of its tests the search reads. it reads the first and the last (`TESTED`):
a naive search for a needle of constant length tests its first and last bytes, and one whose length the loop is
entered with its first byte alone. the search is a loop of its own
ahead of the header: the block in the header's place, which the loop is entered by and
goes back to, tests each guard and, where one fails, passes its parameters on to the header as before. otherwise it
enters the search at the stepping parameter, whose trip computes the condition of each test it reads from
copies of what it reads (the stepping parameter for the loop's, the value the loop was entered with for a parameter
every trip passes back itself), and steps on while the parameter lies below the span's end and some test takes its
edge back, the conditions of more than one test combined by `and` and `not` into one exit, else leaves for the
header at the parameter it reached, so the header runs that trip and every trip after as before. a chain whose first
test reads no memory the trips step through is not extracted: its condition is arithmetic on the stepping parameter and
what is fixed (a triangular nest's inner bound against its start), which a vector computes no faster than the
scalar steps, and its search covers no stream of loads for the lanes to read at once. what does not change from
trip to trip is computed ahead of the search where it runs anywhere without effect, since the trips the search runs
write nothing. for a fixed load, `faultless_at` asks `memory.spans` about the address the copy actually uses. a
folded index is read as signed at its own width before scaling. an index known only by assuming a guard is not a
constant in the copy ahead of that guard. the search runs between two trips of the loop that did anything, so it
reads memory as each trip it skips read it, and the trips it skips are those the loop would have run doing nothing.
the search's own span is the loop's, which its loads are checked over as any early exit's are (`Search`). combining the
tests makes the search read later ones even where the first fails. loads copied for those tests or moved ahead of
the guards take only the alignment their copied addresses prove (`cloned`), even in the search's scalar loop.
where the pass does not take the search, it is taken back and the function left as it was (`mirl.ir.body.rewind`).
a function that requires constant time is left alone.

A loop left scalar keeps one remark, of the first thing that stops it. one the pass does not count, or whose body
branches within a trip, is named by its shape (`remark_scalar`). past that the reading of the trip refuses it at one
instruction (`shape.accesses`), an access that is no stream, a call or an operation the vector loop does not carry, and
the choice of a plan (`choose.choose`) at a value no accumulator holds, an operation the target computes no vector form
of or a store too close to another access. the remark names that operation, load or store and its place
(`mirl.target.remark.Stop`), as the loop's own line tells little of which statement is in the way.

A loop around one that stays scalar may have its own trips run side by side (`mirl.opt.vectorise.nest`), only in a
function that states it may (`FunctionData.uneven`, doc/ir.md 6.8). in any other no nest is read or straightened for it,
so the form adds nothing to what such a function compiles to or takes to compile. the visit asks it of a nest once no innermost loop is left to take, so an inner loop that runs in lanes keeps them, and a nest
`mirl.opt.jam` or `mirl.opt.fields` takes is theirs, as both run earlier. it takes what no lane of the inner loop can,
a float sum above all: lane k runs the whole inner loop for outer trip k, so each sum keeps the source's order and no
relaxation is needed.

- The nest is read (`nest.read`): an outer loop counted by its header, one block up to the inner loop (the prefix), an
  inner loop with no exit but its header's and a start and a bound the outer loop does not define, so it has one count
  for every lane, and one block after it (the suffix), entered from the inner header alone. an inner loop with other
  ways out, or a start or a bound of each lane's own, is read only as one whose lanes part, below. the loops a form may take
  are straightened first (`straighten_loops`), so a chain of blocks is one. either loop's compare is strict, as a closed
  test of a constant already is (`mirl.opt.recount`).
- Each value differs by outer trip in one of four ways (`nest.way`): the same on every trip, a constant step further on
  each, a value for each lane, or carried from the trip before. the lanes read no carried one together, so a total over
  the outer loop is taken in turns. one that is the same or steps stays a scalar, the first lane's. one that is the same
  becomes a vector where a step reads it as one. the reading refuses a nest whose lanes would read as a vector a value
  that steps, or one no vector holds, as an unspecified value a store writes (`nest.read.unvectored`, `base.unlaned`), so
  none fails once its lanes are made. a step is a number of the width of what takes it, where more is cut off. a level
  moves one that steps by the step times its lanes: an integer wraps in its own type, and an address moves by a number of
  its own width, as the outer counter may be too narrow to hold that many.
- Each part runs as vectors, where each can: it only computes and loads, and the suffix stores. every access is plain, and
  its address is the same on every outer trip, for a load, or steps by one element, for a vector load or store. any other is refused, as
  lanes that gather their values one at a time cost more than they save on short inner loops.
- An operation that may stop the program (`instance.may_stop`) runs for all lanes together only where it reads the same on
  every outer trip and no store and no load of an element for each lane comes ahead of it in the trip, the trips of the inner loop
  counted in turn (`nest.read.halting`). so it stops in the first lane's trip, the first to run, with what the trips
  before the level stored in memory and nothing more touched than that trip touches. after a store, that trip's own store
  would be missing from memory, and after such a load a later lane may have faulted on an element no trip reaches. the
  fault of an access alone may come before or after any other access (doc/ir.md 6.1), so it holds none back, and a call, a
  volatile or atomic access and a kept write are refused outright.
- The lanes load ahead of the stores of the trips before them, and store in turn, so each store is held apart from each
  access an outer trip makes ahead of it: by the memory analysis, by a distance that is the same on every trip, or by a
  test ahead of the nest of the bytes each may reach (`mirl.transform.reach`), one claim for each store
  (`mirl.transform.overlap`). a distance counts only between two addresses the inner loop makes nothing of, as there each
  trip has its own, and a run only for an access that does not read the inner counter after its loop, where the counter
  stands past the values the loop's trips take.
- Where the lanes cannot run what comes after the inner loop together, they take turns at it (`nest.ahead`, `nest.turn`).
  it may then be any blocks that stay in the nest and hold no loop, asm or slot: branches, calls, traps, volatile and
  atomic accesses, stores of any address and values carried from trip to trip. the lanes run ahead only what the inner
  loop needs of the prefix, and the inner loop. then a loop over the lanes runs the whole outer trip of each as the
  source has it, the prefix again included, with what the inner loop left that lane in the loop's place: a value of each
  lane's own goes through a slot of the frame, one that steps through a parameter. what the prefix makes for the inner loop
  alone is dead in a turn. where no vector can be made of what the loop needs of the prefix, as of a conversion the target
  has no packed form of, a value that steps or a load of any address, each lane makes its own scalars and a vector is built of
  them (`nest.turn.apiece`). a lane may compute ahead of its turn, go round the inner loop, and load
  what no turn writes. a load that may fault comes ahead of nothing a turn does that is seen from outside: a trap, a call that
  may not return or that writes, a volatile or ordered access. so beside one of those its bytes and alignment are proved
  by its storage and its ranges, as by a slot or a global array and a bounded index (`nest.ahead.safe`). a nest a turn
  may leave is refused, as the loop over the lanes has no way out but its end.
- The lanes go round an inner loop no longer than the program does (`nest.ahead.crossed`). it always ends, but a limit that
  wraps makes of it more trips than any program lives to see, and a turn that stops the program or never comes back keeps
  it from the outer trips after it. so what may do so (`nest.why.stopping`) is refused around an inner loop the lanes may
  leave on different trips, and ahead of one they all leave on one trip, which the first lane's trip runs in the source too
  before it comes to what stands after. a call is known to come back where the `effects` pass says so, and one whose callee
  reads or writes memory counts as one that may trap, as a summary holds the fault of an access and a trap as one fact.
- Where the inner loops of two lanes may run different counts of trips, by a way out a lane's own data decide or by a start
  or bound of its own, the lanes part (`nest.parting`). the loop they share carries a mask of the lanes still in
  (`nest.mask`), which each such way out clears by its comparison, in the order the source tests them. a lane that is out
  goes on computing with the others, and what its turn reads of the trip it left on is held by a choice the mask makes at
  the trip's end: a parameter as it was at that trip's start, and what the trip made as it was made. where such ways out
  lead to different places, or pass different values, the number of the one each lane took is held by the same masks, so
  the first that holds in the source's order wins and its values come from the same trip. a way out whose condition is the
  same for every lane stays a scalar branch.
- A lane past its last trip only computes (`nest.parting.stray`). a loop whose lanes part is refused where a load of it
  has an address of each lane's own or comes after a way out a lane takes for itself, or where it divides, and the lanes'
  operations state none of the facts the source states of theirs. the refusal of loads is the largest limit of the form:
  a walk over a table or a string for each lane stays scalar, also where its index is bounded by the lane's own count, as
  no range is known of a lane past its end.
- The shared loop is left once fewer than two lanes are in, which one sum of the mask tells, or where a way out all take
  holds. each lane then takes its turn, which holds the inner loop too: a lane still in goes round the rest of its trips
  there as a scalar, and one that is out enters what the way out it took leads to. what of the trip's start the inner loop
  alone reads is made again only for a lane still in (`nest.turn.lowered`). one lane is the most to leave to scalar
  code without knowing the data: a scalar trip is never more work than the vectors' trip that holds it, while two lanes
  finished one after the other may take twice what they take together. lanes that are out are not filled again.
- Nothing tells how uneven the counts are, so a nest whose lanes part is taken where a trip with every lane in takes fewer
  instructions for each. it is entered where lanes that all run to the limit they share would earn it back, and where each
  has a limit of its own, where its outer trips fill a level. it can lose where inner loops run few trips, as doc/ir.md
  6.8 says of the statement.
- The lanes double from two (`nest.width`) for as long as an inner trip's vectors take fewer instructions for each lane than
  at the count before. where a vector fills several registers and the trip holds more than there are at once, the loads
  and stores of what lies in memory are counted too (`nest.crowd`), but for a load the target's operations make
  themselves, which its rules tell (`mirl.target.folding.Takes`). every count that pays
  is a level, the widest first, and each level's block runs its lanes, its inner loop (`nest.emit.inner`) the scalar
  count and compare of the first lane.
- The nest is entered as it was where its trips fill no level, where a test ahead finds two accesses that may meet, and
  where the trips save fewer instructions than are ahead of the levels (`nest.width.Chosen`). both sides are counted,
  none is timed. a level saves what its lanes take as scalar trips less what it takes itself. each side takes its loop's
  step, compare and branch once, for the inner loop once in two trips, as the unroller copies either form
  (`choose.cheaper`). what only forms addresses is left out of both, as `mirl.opt.strength` leaves one step of it. ahead
  of the levels are the counts, the runs and their compares, and the splats and constants. the counts are weighed at an
  address's width, or the wider counter's, as a narrow counter holds neither side. the nest also runs the outer
  trips the levels leave.

Where the function asks for it, a nest taken is told of with the lanes of its widest level (`remark.Applied`), a record
apart from the remarks of what was missed, so no requirement reads it and nothing withdraws it. one not taken has a
remark of its own (`remark.Missed.nest`) about its outer loop: what
stopped the reading, each reason in `nest.why`, or that no form fits its loops. one that the inner loop stays scalar stands
beside it and is about that loop's own trips. in any other function a loop that holds another has none. Where a later pass runs the inner loop out, as the lane form (`mirl.opt.lanes`) and unrolling (`mirl.opt.unroll`) do
one of few trips, the outer loop is left an innermost one, and its remark says that it held a loop when the vectoriser
read it and names that loop's branch (`remark_nests`). The driver drops it where the inner loop is still there at the
end of the run. A loop with a vector form inside it has none.

The driver (`visit`) gives each loop one attempt (`attempt`): the loop taken in a vector form, or else a search
extracted from it, and reports the outcome (`Outcome`) once: a take withdraws the loop's remark, and anything but
`kept` ends the sweep so the analyses are read again. The extraction owns the analyses its edits invalidate: it
drops them before it takes the search and again when it rewinds one, and notes the rewound loop's header so no
search is extracted from it again. The driver drops them once more at the end of a sweep that took a loop.

Rules: 1 to 6 of design section 5 are not relied on. the pass makes a branch on the arrays' addresses and changes
how long the code takes, so it declares `Time.guards` and decides in a function that requires constant time what
the function's proof accepts. the proof is the walk over the emitted code, and it trusts what the code states: the
access statements, the frame's extents, the public ranges of slots and the callees' declarations. there:
- the bulk form is never taken, since a copy or fill over a length the run decides is a secret's copy where the
  bytes are secret, and the walk refuses it.
- a loop is taken only where every value a branch the pass makes reads is public: the start, the bound and every
  base and term of a stream, which the trip test, the rounding test and the overlap tests read. the vector loop's
  own branch reads the stepping parameter and the end the trips round down to, made of those. no reduction or
  comparison of the loop decides a branch but an exit's, which the scalar loop decided as well and which must be
  public (`public_tests`): an accumulator is reduced after the vector loop and its other comparisons only mask a
  sum.
- every vector the loop holds and every operation it forms is asked through the function's requirement
  (`split_for`, `holds_for`, `packed`, `direct`), which answers lane by lane wherever the target's rows are not
  timed relative to the lanes under the modes the function's code is read under, so an operation the walk would
  time on a value is never formed. every rule that serves an operation it forms must besides depend on no value at
  all (`mirl.target.vector.untimed`), since a reduction forms lane moves the loop held none of and selection may
  take any rule whose guard holds, or the loop stays scalar on that target.
- a declassification is a step of the loop, a copy of its operand's lanes (`revealed`), so the vectors are secret up to
  it and public after it as the scalars were. a loop with an exit is left scalar where it holds one, since the lanes
  past the exit would be made public and the program never made them so.
- each vector access states what the scalar access it stands for stated (`as_origin`), covering exactly the bytes
  of its trips, so the access statements stay true, and with them every public range of a slot the trips wrote.
  the pass makes no slot and no call, so the frame's extents and the callees' declarations do not change.

- a nest is never taken, as its lanes test counts and addresses the scalar loops did not. its remark says so.

Cost: per loop one look at its header and latch and their uses, one walk of the memory analysis per stream
of distinct bases, and a constant number of instructions made per stream of a loop it takes. it reads the loops, the
inductions and the memory analysis of the function, and reads them again once per sweep that joins blocks
(`straighten`), per loop taken and per search extracted. a walk of a trip enters at most a fixed number of blocks.
