# Loop unrolling

Unrolling: an innermost loop that pays for it is copied, so each trip around the copied loop runs its body twice, or four times
where it carries a reduction, or every trip of it runs as a copy of its own. Two passes do it. `mirl.opt.unroll`
(`UNROLL`) runs each loop it takes in the first of three forms that takes it: the full form, the pair form and the
once form. `mirl.opt.lanes` (`LANES`) runs the lane form ahead of it, a pass of its own so splitting and promotion run
over the functions it changed alone.

The parts sit under `mirl.opt.unroll`, one module per form and one per kind of knowledge the forms share:

| module | what it holds |
|---|---|
| `mirl.opt.unroll` | the pass, the choice of a form per loop, and the rule by which a loop is left alone |
| `mirl.opt.unroll.saving` | what the copies of a loop save and whether that pays for the code they add |
| `mirl.opt.unroll.full` | the full form's plan (`full_of`) and the trips it reads off a constant start and bound |
| `mirl.opt.unroll.fields` | the price of a full form without early exits and the folds that pay for it |
| `mirl.opt.unroll.scan` | the full form's plan for a scan of fixed bytes (`scan_of`) |
| `mirl.opt.unroll.pair` | the pair form's plan (`paired_of`) and its run (`run_paired`) |
| `mirl.opt.unroll.chain` | the reduction ring: the chains a pass of the pair form keeps one per copy |
| `mirl.opt.unroll.across` | what a pass holds across the calls its trips make, against the registers they preserve |
| `mirl.opt.unroll.few` | whether every way into a counted loop leaves fewer trips than a pass of the pair form runs |
| `mirl.opt.unroll.once` | the once form (`run_once`) |
| `mirl.opt.unroll.spread` | the plan of a loop run as copies at known trips (`Spread`), which the full and lane forms make, and its run (`run_spread`) |
| `mirl.opt.lanes` | the lane pass, the lane form's plan (`lanes_of`) and the judging of a function's plans together |
| `mirl.opt.unroll.counted` | what every form reads of a counted loop: the relation it stays under, whether its test leaves at a number and its bound as it stands |
| `mirl.opt.unroll.bits` | what a copy knows of an integer's low bits, and of an integer it reads from a fixed table |
| `mirl.opt.unroll.copies` | the edits every form makes on its copies |

Each form is a plan read off the loop as it stands, `none` where the form does not take it, and a run that edits the
function by that plan alone. Every form copies the loop's blocks with `mirl.ir.cfg.copy.region` and reads and routes
values through `mirl.transform.region`, which `mirl.opt.jam`, `mirl.opt.unswitch` and `mirl.opt.reuse` share.

## What pays

A loop is copied for what a pass of its copies saves, not for its length alone (`mirl.opt.unroll.saving`). What a copy
saves is read off the loop as it stands:

- the test of a counted loop, a compare and a branch, in each copy whose outcome is known (`steered`).
- the step of each stepping parameter that only accesses, address steps and the dropped test read, where the target names
  a trip's steps past an address in the access's own operand (`mirl.target.folding`). A parameter the body computes with
  needs its sum in each copy, so its step is not saved. A target that names no such address saves none.
- the moves that hand one parameter another's value (`moved`), as a loop that shifts its state along makes them. They
  are counted by following the header's arguments back through the trips of a pass: what one trip moves times the trips,
  less what the whole pass moves. A value is followed from the header to the latch through the parameters of the blocks
  between them, up to a branch whose way is not known (`handed`). A move is one instruction, and two, a load and a
  store, for as many of them as the loop holds values past the registers (`priced`, by the count `mirl.opt.hoist.peak`
  takes).

A loop of known trips that runs as one copy per trip knows more. Each stepping parameter that starts at a constant is a
constant in each copy, so a trip saves every instruction that reads nothing but constants then, the loads of a fixed
global at such an address and the branches and selects on one (`spelled`). None of its moves stay, and the way each trip
takes through the branches its number decides is known, so the moves behind such a branch are counted too
(`handed_over`): a loop that permutes its state on every trip but the last is an example.

The work of a trip is its instructions and those of the bodies its calls run, each counted once (`measured`). That is a
lower bound, as a body may loop. Only the calls every trip makes count, as a trip that goes past a call does not do its
work. What a call runs is `mirl.pass.analysis.weight`'s to say. A call through a value, as one of a callback, counts as
the largest of the functions whose address the module takes and whose parameters and results are the call's. Another
object may hand it a function the module never sees, so this is an estimate. It decides what a copy is worth and never
whether it is right, so a wrong one costs speed or size and no more. Where the unit does not show what a call runs, as
with a call that starts a thread or one through a value no such function fits, the work is unknown, so no share of it is
known to be saved and the loop is not copied for a share.

`pays` weighs the saving against the growth: the share of a trip's work that is saved has to be at least `LEAST` in
`PASS` of the loop's relative growth. The saving is made on every trip and the growth is held once, so a loop that grows
fifteen times over has to save fifteen times the share of one that doubles. `LEAST` is the test and one step, the least
a copy of a counted loop over arrays saves. The ratio is a judgement, as no target states what a byte of code is worth,
and it leaves the pair form of such a loop where it has always stopped.

| form | what it stands in place of | growth, in the loop's length |
|---|---|---|
| once, pair | the loop | 1 |
| ring of `WAYS`, where a pass saves more than two of the pair form | the loop | `WAYS` less 1 |

The once form drops no test, so it saves only moves, and a loop that hands nothing along is left as it is.

The full form, of a loop of known trips or a scan, is weighed by another measure (`whole`). A copy in a pass runs once a
pass, and a copy for each trip runs once an entry. What an instruction it adds earns is then the share saved times the
entries, and the trips cancel out. So the full form pays by a fixed share, six in 64, whatever the trips: the share the
pair form's growth has to save over two trips. How often the loop is entered is not known. Nothing in the IR says that
a function runs once, so every loop counts as entered often. Copies that leave the code no longer than the loop was pay
whatever its work is.

The share is a judgement like the ratio. Half of it changes one of LangBench's programs, a loop over six spheres that is
then copied, and adds 0.09% to mach's text. Twice it gives up
loops in nbody, dijkstra and blake3.

As the trips cancel out, the share does not say how far one loop may grow its function. `TRIPS` does, and it is a judgement
too. Without it a loop of 256 trips is copied 256 times: LangBench's mandelbrot then runs 28% fewer instructions in
eight times the code.

`BUDGET` bounds the instructions all the copies hold together for the sake of the passes after them. It is no part of the
choice. Those passes take time in proportion to what the copies hold, about 75 thousand instructions for each one
emitted, up to the bound.

The count does not ask what the copies hold in registers. A pass holds two trips' values at once only where a later pass
moves them together, which is that pass's to price, as packing does (`mirl.opt.pack.held`).

The length is the one the loop will have, so that a source's spelling does not decide. A bit select and a majority are
shortened once the code is legal and counted as if they were already (`mirl.opt.algebraic.shortened`). Shortening them
ahead of the copies instead would cost the copies what they share: a majority of a value and the two of the trips before
keeps an and the next trip also takes, which only shows once the trips stand side by side.

## The pair form

a counted loop (`mirl.pass.analysis.induction`) runs as pairs of trips with one test per pair. its count is known
before it runs where it stays while its stepping parameter differs from the bound, stepping by a power of two the
distance from the start to the bound is a multiple of (one always is), or while the parameter lies below or above
the bound, stepping toward it by one, its test reading the parameter itself, and a loop whose header is its latch
is taken only in the first of these. its blocks are copied twice (`mirl.ir.cfg.copy.region`), the two copies
making the pair loop: the first copy's back edge enters the second copy's header, the second's enters the first's,
and the test of one copy goes, its branch becoming a jump into the loop. the test kept is the first copy's where
the header tests ahead of the trip, so rotation (`mirl.opt.rotate`) later moves it to the pair's bottom, and the
second copy's where the header is the latch, so the pair already ends at its test.

the number of tests that stay before the one that leaves is the trips, or one fewer where the test reads the sum
the latch passes, and its parity is a bit of the distance from the start to the bound: bit k for a step of 2^k, as
the distance is the trips times the step, modulo the width. the pair loop leaves only at the copy that keeps its
test, so the tests that stay before it must be even when the first copy keeps it and odd when the second does.
every edge into the loop from outside it enters a block that takes the header's parameters, tests that bit of the
start it is passed and enters the pair loop where the parity is already right, and otherwise the loop itself, whose
back edge now enters the pair loop: one trip runs ahead, peeled, and the parity is right after it. an edge whose
start and the bound are constants, or whose start is the bound itself, has its parity read off them and enters its
block directly, and where every edge enters the pair loop so, the loop itself, which nothing then enters, goes
(`mirl.ir.body.erase_unreached`). a loop bounded
below or above runs no trip where the start fails its test, which both ways first test, so the bit read there is
of no account. every way the code takes tests at the points the loop tested, with the same values, and leaves at
the test it left at. the second copy's blocks a jump alone enters are merged into the first copy's latch
(`mirl.ir.body.splice`), so a loop whose body is one block runs a pair in one block, which selection reads whole.

each stepping parameter of the second copy's header holds the sum the first copy's latch passes it, the first
copy's parameter plus the step, so the second copy reads that sum in its place and its own sum becomes the first
copy's parameter plus twice the step, which wraps where the two steps did: a pair advances the parameter once. the
parameter goes. a value of the loop that code after it reads is read there through a new parameter of the block
the loop leaves to, which the loop's exit edge passes the value and the pair loop's passes its copy, and a debug
record after the loop that read it reads the parameter.

## The reduction ring

a counted loop that carries a reduction (`Chain`): a parameter combined each trip by an operation that regroups
exactly, or a float sum or product where the build permits float reassociation (`mirl.transform.reduction`), runs
passes of WAYS trips the same way, WAYS copies in a ring, every test but one going: the gate reads the trips left
modulo a pass, and the loop itself runs trips ahead, its back edge entering the gate, until they are a whole number
of passes. a stepping parameter that comes round to where it was in fewer than WAYS steps, as an `i8` stepping by 128
does in two, cannot tell the trips apart modulo WAYS, and its loop runs in pairs. each copy combines into a chain of
its own, a parameter of every copy's header that starts at the operation's identity, so the partial results of trips
one after another are computed side by side, and an edge leaving the pass loop passes the chains combined where it
passed the one. the chains keep exactly the result of the one where the operation regroups exactly, which is what the
relaxation grants a float sum. a debug record of the pass loop that read the one reads nothing, as no value there
holds the reduction whole.

## Calls

a call keeps the values the code after it reads only in the registers its convention preserves, six integer ones and no
other on sysv64 and ten and eight on aapcs64, so copies of a loop that calls on every trip are weighed against those and
not against all the target has (`mirl.opt.unroll.across`). a trip holds the most values live across one of its calls
(`mirl.opt.hoist.peak`) and the constants the loop keeps in registers (`made_again`). what a pass
holds beside that, for each reduction, depends on its copies:

- with a chain per copy, as many more chains as it has copies but one. where the registers run out, the chains of that
  bank stay one (`join_crowded`), and the loop runs as many copies.
- with one chain for `WAYS` copies, nothing. each copy adds to the chain before the next one's call, as the rule that
  combines the parameter last (`mirl.opt.algebraic`) reads one sum of two parts and not a longer one. so a ring spills
  nothing a trip does not, and only the pair form is charged.
- in a pass of two copies, one value more either way, as what the first copy adds waits while the second runs, in a
  chain of its own or to be added with the second's. each value past the registers is stored and loaded once a pass,
  and the two instructions count against what the pass saves (`spilled`).

a reduction the convention preserves no register for, as a float sum on sysv64, is stored and loaded on every trip as
the loop stands. a chain per copy costs no instruction more there, and the copies no longer wait for one another's
store, so it keeps its chains.

## The once form

any other loop is copied once where that pays. every back edge of the loop then enters the copy's header and every back edge of
the copy enters the loop's header, so a trip runs the loop's body and then the copy's. each copy keeps every exit
test of its own, so the loop leaves after exactly the trips it left after before, whatever its trip count: none,
one, or one past the copies. a value read after it is routed through the exit block in the same way.

## The full form

the full form: a counted loop whose every entry passes one constant start and whose bound is a constant runs as a
chain of copies, one per trip. each trip's stepping parameter is the start plus its steps, so the test's outcome
is known at the parameter's width and the compare's signedness: the copies whose test stays jump on to the next
copy, the first whose test leaves only leaves, and the loop itself goes. each copy's stepping parameter is the
constant its trip reads, and each copy keeps every other exit as a branch out of it, so the chain leaves after
exactly the trips the loop left after, at the exit it left at. it takes a loop whose trips are at most TRIPS and whose
copies hold at most BUDGET instructions together. its exits may leave to several blocks, each entered from the
loop alone, as a `brk` and the test leave to blocks of their own: a value read after it is read through parameters
of those blocks and, where paths from several of them join, of the block they join at (`mirl.transform.region.close`).

a loop takes this form ahead of the others where the share it saves pays. a loop without other exits takes it too where
that share does not show what the copies fold: two to eight trips from one entry, a header testing the stepping parameter
alone ahead of a straight-line body, and a fold on every trip (`mirl.opt.unroll.fields`). the body reads up to four scalar floats from one row of a fixed table,
selected by a stepping index or the byte offset strength reduction made of it. `mirl.opt.fixed.probe` reads every
field at every trip as the folder would, and the folder must give a number for one direct sum, difference, product or
quotient of those reads on every trip, under the build's float rules. the query makes no IR and follows no result.

the copies together may leave at most `LEFT` instructions of the body. charge each read for a possible
constant pool reference and take off only its single-use member address and the one operation proved to fold. the
original size and copy limits still apply before these deductions. spreading and the following passes make the same
edits as for other full forms, without changing the order of the remaining float operations.

a scan can also give the full form its trips. the header alone leaves, when an ordinary byte load equals a constant.
the one entry starts at a fixed global's address and the latch advances the pointer by one byte, or an index from
zero by one on an unchanged base. in either case the address on trip `j` is byte `j` of the global. `scan_of` reads
only a packed byte initializer, stopping at the first match, before any secret byte, at the end of the object or
after TRIPS + 1 tests. a match at `j` gives `j` trips and one last header, even for `j` zero. the same copy budget
applies. the copies keep the effects of each trip and the last header, and no parameter is made constant by the plan.

## The lane form

the lane form, a pass of its own (`LANES`) that runs ahead of the copying above: a counted loop that reaches a slot
(`alloca`) at an offset that moves with its stepping parameter is copied as many times as make each such offset a
constant, so the slot can leave memory, which splitting and promotion then do (`mirl.opt.split`, `mirl.transform.promote`,
run after the pass over the functions it changed). what
a copy knows of an integer is its low bits, read through sums, differences, products, left shifts by a constant,
masks, unsigned remainders by a power of two and widenings from what it knows of the stepping parameter, so
`h[i & 7]`, `h[i % 8]` of a parameter the ranges show is not negative, and `h[(i + 1) & 7]` are each a constant in a
copy that knows the low three bits of `i`. an integer loaded from a fixed global is known too where the copy knows
every index of its address and `mirl.opt.fixed.probe` reads a number there, so `m[PERM[i]]`, as a permutation, a
swizzle or a zigzag order is written, is at a constant offset in each copy that knows `i`. whether a table's element is known
turns on the number the copy knows and not only on how many bits, since an index may lie outside the table, so an offset
settles only where every copy that makes the access knows it. the loop steps by one toward a bound it stays below, above or unequal to,
its header tests ahead of the trip and is not its one latch, and every edge into it passes a public start.

where every start is one constant, the bound a constant and the trips at most MOST, the trips are copied as a chain
with no test, each copy's offsets the constants its trip reads, and the last copy only leaves. otherwise the copies
run a pass of 2^k trips, the fewest that settle every offset such a pass settles, k from 1 while 2^k is at most
MOST, where the starts' low k bits are known and agree: a constant's, or zero where they are clear (`clear_low`). a
ring of 2^k copies with no test runs while a guard ahead of it finds a whole pass left, the distance from the stepping
parameter to the bound, read unsigned, past 2^k - 1, and a chain of 2^k copies, each testing as the loop did, runs
what is left, at most 2^k - 1 trips, so its last copy only leaves. a loop that stays below or above its bound is
entered through a test that its start stays ahead of the guard, so the guard reads every parameter on the right side
of the bound. the ring and the chain each start at a parameter whose low k bits are the starts', so each copy's
offsets are constants. a later copy of a chain reads the first copy's stepping parameters plus its steps, rather than
a chain of sums, and the loop itself goes. the copies hold at most BUDGET instructions together.

a loop takes the lane form only where a slot it reaches so leaves memory: its address escapes nowhere, no secret
offset moves it, no kept or volatile access touches it, and every other access of it is at a constant offset or one
a lane form taken makes constant. the forms are judged together until none is dropped, so two loops over one slot,
as a ring that hashes into it and a loop of a constant count that reads it out, take it out of memory together. the
copies cost instructions and code, and what they buy is every load and store of the slot, which a trip otherwise makes
through memory at an offset it computes, a chain of store and load forwarding on every lane it updates.

## What is left alone

the rule by which a loop is left alone: it holds another loop, its copies save too little for their
length (`mirl.opt.unroll.saving`), it holds a slot (`alloca`)
or an inline assembly item (whose text may define a label once), its exits leave to more than one block and it takes no
full form, a value of it is read after it while it has no exit, or its header is the function's entry. a loop headed by
a dispatch, a multi-way branch or the chain of tests one is made from that the target takes through a table
(`mirl.opt.switch.dispatch_of`), is left alone too where it takes no full form, two blocks or more return to the header
by a jump alone and no two arms run into one block of the loop before it, a block that only jumps on passed by. every
trip runs the dispatch, so a copy drops no test. layout ends each of those blocks in a dispatch of its own
(`mirl.machine.layout.dispatch`), which it does for the dispatch at the loop's head alone, so a copy would double the
arms and leave half of them sharing one jump. arms that share a way back, as the step past each instruction where an
interpreter's arms do not take it themselves, share its one dispatch, so such a loop is copied as any other, which gives
them a second. a full form's trips are known, and the trip may decide the case. a loop the pair form would take is left
alone too where every edge into it enters it fewer trips from its bound than a pass runs (`few`), since no pass would
ever run: the start the edge passes is where the trips were rounded down to a multiple of a power of two, or the edge is
taken where they round down to none or where the loop's own test leaves. so the loop for the rest that a loop over
vectors of four lanes leaves stays the one trip at a time it is. where the loop over vectors tests its arrays for an
overlap first, the same loop runs every trip where they do overlap, so that edge enters it with any number of trips and
it is copied as any other. a loop whose exits all leave to one block that code outside it enters too, as each version of
a loop a guard chose between does, is first given a block of its own for them to enter (`mirl.ir.cfg.edge.gather`),
which goes on to that block. a counted loop whose start or bound is secret
takes no pair form, which would branch on them.

a loop that holds an instruction the invocations of a shader run together (`mirl.ir.together`), as a barrier or a group
operation, takes neither the pair form nor the lane form's ring. both pick the copy a trip runs in by the trips left, so
invocations with different numbers left would run one trip in different copies, each meeting only part of the others. the
once form picks it by the trips run, and a chain that runs every trip gives each trip its one copy, so those are the same
for all of them.

## Cost and constant time

it costs each loop it copies its instructions and the uses of its values, and where a loop reaches a slot through an
offset its parameter moves, a walk of each such offset and one scan of the function per slot the lane forms reach.
it reads the function's loops and inductions (and through them its graph and dominator tree), reading a loop's bound off its compare as it stands
when the loop is reached, since copying an earlier loop may route that value through a parameter. it changes which branches the code takes and how long
a trip runs, so it breaks constant time and every function that requires it is skipped.
