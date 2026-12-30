# Loop-carried values

carrying of a place through a loop: a place the loop writes only by plain stores of exactly its bytes is read in the
loop as the value it holds, carried around the back edge, instead of loaded on every trip

a place is one sized scalar (an integer, a float, a pointer or a vector) at an address the loop does not define, so
every trip reaches the same bytes, or at an address that moves by the same bytes on every trip (below). its accesses in the loop are the plain loads and stores (not volatile, kept or
ordered) whose place is exactly that one (`memory.Alias.must`), all of one type and one secrecy, at least one of them
a store or a call it is lent to (below). every other instruction of the loop that writes or orders an access must
touch none of its bytes: one that may, a call, a fence, a store of another place that overlaps it, a slot marker of
its slot, keeps it in memory. a place nothing of the loop writes is invariant, which loop invariant code motion takes
(`mirl.opt.licm`).

The place shared by those accesses is found at the header (`memory.effect_at`), before any test of the trip.
Even a constant offset proved only past such a test cannot justify a load on entry, a reload or a store on exit.
The first access represents the group's bytes, not the pointer a new access may use. Each candidate load
must justify its own address. For a place that does not move, the chosen load supplies the address of every
new access, including a reload after a call, a store before one and a store on exit. If no entry value is
needed, a reload still needs a proven load address.

a place that does not move and lies in a private slot (`memory.Place.private`) is lent to each call of the loop that
reaches it, one neither ordered nor kept: the slot's address escapes only to calls that keep it within the call, so
such a call reaches the place only as the slot it names among its places. the call stands among the place's accesses
in program order. memory must hold what the place holds ahead of it, for the callee to read, and where the call may
write, the place holds after it what a load of it made right after the call reads, at the address of a load of it,
which the loop does not define. a place a lent call may write and no store of the loop writes is carried as well, as
loop invariant code motion cannot take it.

the stores stay where they are unless they leave the loop (below), so memory holds what it held at every point, on
every path out of the loop and at every read the place does not own. the value the place holds
at each point of the loop is found as single assignment form is: at the header it is a new parameter, at a store the
value stored, and at a block entered from several blocks of the loop that carry different values a new parameter of
that block, each edge passing the value at the end of its source. the values are found by an optimistic walk of the
loop's blocks to a fixed point, where every block's value at entry is the one value its predecessors end with or its
own parameter, so a value reaches a block only where it holds on every path into it. a parameter is made only where
a load reads it, directly or through the edges of another one made.

the header's parameter is entered from outside the loop with a load of the place made at the end of the preheader
(`mirl.transform.preheader`), which now runs on every entry to the loop, so it is made only where that load cannot fault
where the loop's own access would not have first: a load of the place stands in the header before any other
instruction that traps or writes, plain reads whose one trap is a fault aside, as loop invariant code motion asks of a
load it moves (`mirl.opt.instance.past`), the loads of other places
carried before it in the same order passed over, or the place lies inside a global or a promised range
or a slot, with every pointer it is formed through also in range (`memory.moved`). a place whose first access
in the header is a store needs no load, since every trip stores it before reading it.

A load that runs on every entry proves its stated alignment. readable or writable bytes alone do not. a copy made
where its original may not run, including a reload or a store on exit, uses at most the alignment the address or
such an entry load proves (`Group.align`).

a moving place is at an address the loop defines that is a stepping parameter of its header
(`mirl.pass.analysis.induction`) plus an offset the loop does not define, or a base the loop does not define plus a
multiple of such a parameter at the pointer's width, so the place a trip reaches lies the parameter's step, in bytes,
past the one the trip before reached. a place a load reads one such step behind a place the loop stores is the
bytes that store wrote on the trip before: its value on entry to the header is fed, on each edge back into it, by
what the place ahead holds at the end of the edge's source, and on the first trip by a load of the place where the
parameter holds what the loop is entered with. a chain of such places, each a step behind the next, feeds down the
chain, and the place at the head of one, which no place a step ahead feeds, is new bytes on every trip, so it is
carried only where no load reads what it holds on entry to the header. the conditions above hold of each place of a
chain within one trip, every writer of the loop compared with it at one value of the parameter: a writer that
touches the bytes a place feeds the next trip touches them either on the trip that stored them, where it overlaps
the place ahead, or on the trip that reads them, where it overlaps the place behind. two moving places of one type
and one secrecy a step apart are of one chain, and a step smaller than the place leaves it overlapping its neighbour
in the trip, a writer of it, so it is not carried.

the load of a moving place's entry value is made at the end of the preheader at an address formed as the loop forms
it, each header parameter it reads taking what the loop is entered with, so every instruction that forms it is one
that may run anywhere. it is made where the header rule above holds, where the place it reaches on every entry lies
inside a readable range, or where the block that enters the header reached all of its bytes with an unmasked
access followed up to the block's branch by nothing that may end that memory's life: a call, an access of no stated
size or reaching anywhere, or one ordered against others (`memory.covers`). the copy takes only the alignment
proved on every incoming edge. `memory.moved` and `memory.covers` walk the actual load address in the block
each edge leaves, substituting all the header arguments that form its pointer and integer steps, including
those that disappear from the final offset.

a carried place that does not move may also leave its stores to the loop's exits, so a trip keeps it in a register
alone. that needs a load of it on entry to the header, as above, and no instruction of the loop but its own accesses
may read or write a byte of it, which a call, a fence or an access a proof does not hold apart all may. the place's
value at the source of each exit edge is then what memory would hold there, and the edge enters a block of its own
that stores it and goes on to the edge's target. where the call holds the place writable throughout
(`memory.owned`), or it lies in a private slot whose storage is its own wherever the header reaches
(`memory.live_from`), that store is made on every exit. otherwise a loop that never stored the place must not write it,
which a conditional store the loop skipped on every trip would not have, so the store is made only where its bits
differ from those the entry load read, a float compared as the integer of its width, and the place must be a public
integer or float. a place that ends a trip holding its entry bits holds what memory held, whether or not the loop
stored it, so skipping that store changes nothing a later read sees. the stores in the loop then go, and each call
the place is lent to is preceded by a store of what the place holds there, so the callee reads what the program
stored. that store and the call's own writes leave memory holding bits the entry load never read, so the test of
those bits cannot tell a place the loop left alone, and a place lent to a call leaves its stores only where it is
held writable. whether a
place's stores may leave is settled before any is carried: the header rule above passes a store that leaves, as it
no longer stands in the loop, and a place that loses its way out puts the others' rule back to the stores standing,
until none changes.

loops are taken innermost first, so a place an inner loop carries is carried by the loop around it too, its inner
preheader's load becoming the value the outer loop carries. a loop whose header is the function's entry has no
preheader and is left alone.

it costs, per loop, one memory query per access and one comparison of each writer with each place, then per place
carried one walk of the loop's blocks per round of the fixed point, and per place whose stores leave one memory query
per instruction of the loop and a block or two per exit. a moving place adds a comparison with each other
place for its chain, and for its entry a walk back over each block that enters the loop and a copy of what forms its
address. it reads the loops, their inductions and the memory analysis. it
removes loads, which changes when a function's memory traffic happens, so it breaks constant time and every
function that requires it is skipped.

where the build asks for remarks, a place a store of the loop may overlap keeps its first load a remark naming that
store, when every writer that keeps it is a plain store of bytes that may differ from its own
(`mirl.target.remark.kept`, a `hoist` remark whose missing fact is `apart`). looking for remarks never changes what is carried.
