# Packing within a block

Packing: isomorphic operations of one block on adjacent scalars of one object become vector operations of the lanes
the target's units hold (`mirl.opt.pack`)

A group is taken at its roots, one per lane, of which there are two kinds:
- a run of stores of one block to adjacent scalars of one object, record fields or array elements at consecutive
  offsets, each of one integer or float type as wide as its bytes, plain (no volatile, kept, coherent or ordered
  access), the memory analysis placing each at one base and one offset form a whole number of elements past the first
  (`memory.distance`). a run starts at a store no other candidate within `WINDOW` of it lies one element below, and its
  stores are found within the same.
- long operations of one block (`cost.LONG`: `fdiv` and `fsqrt`), alike and a fixed number of the block's long operations
  apart, at most `APART`, as the copies of an unrolled trip stand. a unit holds each while it computes, over one lane or
  many, so where the next trip of a loop asks for it again, computing two at once is worth taking their lanes out of the
  vector for the scalars that read them, a sum whose order is stated among them. in straight code, or a trip that makes
  a call or runs a loop, the unit stands idle and the first lane would only wait for the last, so there one costs what
  any operation does. they are sought once the block's stores took theirs, from the last one up.

The values the stores write, or the long operations give, are the lanes of a tree read down from them, each node a run of
one value per lane (`Form`), and two operands that are one run share one node:
- a splat: one value in every lane, made once.
- a load run: plain loads of the lanes' type, each read by the group alone, standing in the block, lane `k` loading the
  element `k` elements past lane 0's, which one vector load at lane 0's address reads in their place without waiting for
  a store (below).
- an operation: the same operation of one to three operands in every lane, each read by the group alone and standing in
  the block, whose row states it lanewise (`mirl.ir.opcode.row.lanewise`, which the vectoriser reads too), never
  trapping, reading and writing no memory and taking no immediate, every operand of it and
  its result of the lanes' type, every lane with the same flags. its operands at each position are the lanes of a node
  below it. a lanewise operation gives each lane from the same lane of its operands, so each lane computes in the vector
  exactly what it computed alone, a float's rounding included: nothing is regrouped, so no float permission (`relax`)
  is read and the results are bit-identical to the scalar code's.
- a gather: any other lanes, built into a vector of the values they are, which stay as they were.

What the pass forms is the target's to answer, asked as the vector legalisation asks it of the function
(`mirl.transform.packs`). a group takes a count of lanes, a power of two of at least two, only where the target holds a vector
of that many lanes of the type whole in one piece (`piece_of`), a unit computes every operation of the tree packed by a
row it states, and every splat and gather by a row of its own (`served_whole`). so a
target with no vector unit packs nothing, and one adding a unit or a row packs more with no change here. the count is
the most a run of stores holds that the target serves, and a run longer than it is taken again from where it stopped,
so three floats on sse pack two and leave the third scalar. a tree whose vector form costs no fewer instructions than
its lanes do alone is left (`saved`): each node costs the instructions its row states for it packed, and each lane of
it those the row states for the scalar (`mirl.target.capability.Operation`), a long operation `HELD` times them in a
loop that holds no other and makes no call, a gather one per lane and each lane of a long root its taking out (`vextract`),
so a group gathering what it stores is never packed. a tree that computes no operation, a run
of loads stored as they were, is a move of bytes, which is left to the pass over moves below.

What a group saves is weighed against the registers it holds (`mirl.opt.pack.held`). Its vector form is made at the last
root, so what the first lanes read stays alive down to there, and what reads their results waits past it. Over the
instructions whose order changes, the pass counts the floats and vectors alive at once as the block stands and as it
would be with the group made. Each one more than the build's registers hold (`hoist.registers`), or than were alive
already where that is more, costs `RELOAD` instructions, the store and the load of a value kept on the stack. A group
that saves no more than that is left. The count holds for any group, whatever its roots, so a pair of divides with
registers to spare is made and the same pair in a full block is not. Integers and addresses are not counted, since a
group changes the place of none but the addresses of its accesses. Every value counts as held in a register, also one
loaded that its reader could take from memory itself, so a group may be left that would have put nothing on the stack.

The vector form is made just ahead of the group's last root and stands for every load, operation and store of the
tree, so each load moves down to it, and each store but the last moves down to it too, after the loads. an instruction
between a moved access and that point that is not of the group may touch none of its bytes (`memory.conflicts`), and
one between a moved store and it must besides never trap or leave the block another way (`quiet`: an operation that
may run anywhere and writes nothing, or a plain load), a call among them, so the store happens wherever it happened.
a load of the group standing after one of its stores reads ahead of it in the vector form, so the two must touch no
byte in common. the stores of the group write bytes apart and one vector store writes them all. each vector access is
at lane 0's address, states the flags every lane stated alike, and the alignment that address is known to hold
(`memory.place_align`) or the first lane stated, at most the vector's size. one below the vector's size is made only
where the target carries out a misaligned access, as the vectoriser requires. the instructions the group took are
erased once nothing reads them, so the block's next group meets none of them.

A long root's value may be read between it and the last one. what reads it there goes past the last root, in order, with
what reads that and what must stay behind either, the accesses that touch one byte and those neither of which is
`quiet` (`mirl.opt.pack.late`). the group is left where a root is among them, so where one lane reads another.

A load run is no node where its vector load would wait (`mirl.opt.pack.stall`): a processor forwards a store still on
its way to memory to a load only where the one store holds every byte the load reads, so a store of some of the bytes the
vector load would read and not all of them makes it wait for memory, while the lanes' own loads are each given their own
store's value. The other way round, a lane read out of what a vector store wrote, forwards. The lanes are then a gather
of their loads, which the cost weighs as any other, so a computed group may still pay and a move, which is nothing but
its loads, is left. The walk goes back from the run's first load over the blocks control comes from, the `WINDOW` stores
nearest, `REACH` instructions and `WINDOW` blocks at most:
- of the loop whose trips move the load's address it reads the trip the load is in and then leaves by the loop's entry,
  since an earlier trip reads other bytes. a loop that holds the load and does not move it is not left, since only the
  first of its trips could wait.
- a store at the load's base and offset form lies a known distance from it (`memory.distance`).
- two that values move apart, as one loop over an array of records writes a field the next loop reads, meet where the
  narrower store lies, modulo the stride both move by, in the bytes the load reads (`memory.moving`). they are taken to
  be on their way still where the ranges bound the places the two move over, and as many stores as lie between for each
  of them come to no more than `WINDOW`. an array of unknown or of many elements has left for memory by then.
The stores of a group that will be taken write as one, and whether one is taken may rest on another, as two bodies of a
loop's trip each write what the other's next trip loads. so the groups that store are judged before any is made
(`pack.judge`), and the plan (`mirl.opt.pack.plan`) holds what each store will write once they are: each is taken first as
though no load waited, then each run is cut anew by what the plan has the stores write, so one lane that would wait
leaves the lanes past it a group of their own. a store that comes to write less, since its group was dropped or cut
smaller, has the groups whose loads read it judged again and no others, and one judged again is only cut into parts of
itself, so a store changes no more often than its group can be halved. what is left is a set no load of which waits, and a
group whose stores stay narrow drops those that load them in turn. the groups are then made as they were judged, with
no walk of their own.

The pass runs after the vectoriser, which takes the loops it can take whole, and ahead of unrolling, which then copies
the packed body, and of contraction, which fuses only what a unit packs. It runs again over the functions unrolling changed
(`mirl.pass.rows`), since the copies of a trip put the long operations of several trips in one block. a function that states `vectorise(never)` is
left alone.

A move of a record is made of words by the legalisations of aggregates and of the convention
(`mirl.transform.moves`), so a slot it reads can still be taken out of memory. What stays in memory past that is a run
of loads stored as they were, and a second pass of the same groups, `mirl.opt.pack.MOVES`, which a register family runs
once its slots are promoted, takes those and no other: the most lanes a unit holds in one piece, and the words past
them as they stood. Its vector load is made where the group's last load stands, not at its last store, since the
stores of the record's other groups lie between and may write the bytes read where source and destination may overlap.
So every load of a record still stands ahead of every store of it. The pass declares `Time.breaks`, so a function that requires constant time keeps its word moves, and a volatile
move is of no group.

Rules: the pass over the groups that compute changes how long the code takes, so it declares `Time.guards` and decides
in a function that requires constant time what the function's proof accepts:
- every question it asks of the target is asked through the function's requirement, which takes a vector the target
  times relative to its lanes lane by lane, and a group of such a vector is left (`piece_of`).
- every row serving an operation it forms must besides depend on no value (`packs.asked`, `untimed`).
- each vector access covers exactly the bytes its lanes covered and states what they stated alike, so the access
  statements stay true.
- a vector is as secret as any lane of it.
- it makes no branch, slot or call.

Growth: a node's form is the axis new members join along, each stating what it costs and which question the target
answers for it: a conversion of the lanes, a comparison and a select, the operands of a commutative operation taken in
the order that matches, loads in another order through a shuffle, and a lane extracted for a reader outside the tree
below its root, which today makes its value a gather. the roots are the other axis: a kind states where its lanes end,
what the vector form does with them and what that costs. a long operation is one more row of `LONG`, and a reduction of
the lanes into one value is a kind a member may add, under the reassociation rules the vectoriser's reductions read
(`mirl.transform.reduction`).

Cost: per block a compare of each candidate store with those within `WINDOW` of it, again at each judging of a block that
holds a group and at the making, and per group a tree of at most `NODES` nodes and a walk of the instructions between
the group's first access and its last root. the count tried first is the widest the function's code holds (`widest`). a
long operation is tried at `APART` spacings of that many lanes, the first root and the last within `REACH` instructions.
the instructions of a block that holds two candidates are numbered once at each of these, which tells a group's first
and last members, and a group that moves others past its last root numbers those between its roots anew. a load run's
walk reads at most `WINDOW` stores, `REACH` instructions and `WINDOW` blocks, a group is judged again at most once for
each change of a store its loads read, and a loop with a long operation is read once for the length of its trip.
