# The scan

`mirl.machine.alloc.scan` is one round's linear scan over the live intervals of the round's virtual form. It reads the
form, its liveness (`alloc.live`) and the allowed locations (`alloc.allowed`), and gives a `scan.Result`: a location
for every virtual register, or the spills and the halves given a value of their own that the next round's form
must change ([alloc.md](alloc.md), "Inside allocation"). `alloc.allocate` runs the rounds and stops at the first whose
result is `settled`.

The scan's parts are modules under it, each working on the records of `scan.model`:

| module | what it holds |
|---|---|
| `scan` | `run`, the order of its steps, and the result and storage the allocator holds across rounds |
| `scan.model` | the records: the result, the storage kept across rounds, the view of it one scan works through (`Scan`), the states of a bundle in the walk |
| `scan.bundle` | the bundles: ties joined, bundles formed, clashing ties split, each bundle described |
| `scan.sets` | the active and inactive sets and the heaps that move a bundle between them |
| `scan.candidate` | what is asked of a candidate location: its classes, whether it is free or held, the constraints it stands against, the saves it opens |
| `scan.prefer` | the locations a bundle prefers: its copies' hint, its preference group's locations and claims, the locations its group is better kept out of |
| `scan.place` | the walk: each bundle placed, evicting, split or spilled |
| `scan.earn` | whether each preserved register the round uses earns its save |

## Bundles

virtual registers a tie joins are one bundle, given one location: a bundle
is the union of its members' segments, its weight their weights summed and
its density that weight over the positions it covers. a member's weight
is what giving it up adds: a store at each write and a reload at each
read, or the making again of a value made again, at what the target's table
states its instruction costs (`cost.making`). a piece or a loop's own
value was entered from its home already, so giving it up adds no store and
saves the one reload that entered it. a half's own value stands whatever
becomes of its bundle, so it weighs nothing (`bundle.charge`). a tie whose two
halves meet, or a bundle whose members meet, cannot be one location, so
the round gives the source half of each such tie a value of its own, or the
destination half when the source is already one, and stops there. so do
members pinned to different locations, whose pins each get a value of
their own.

## Tied forms

selection states the other forms a tied row may take beside the one it
chose (`mirl.machine.tie`), each tying another operand the same value
reaches, as a commuting multiply-add's 213 and 231 forms, and the round
gets, for each instruction of its form, the choice it may take its form
from. a destination written there alone, read by a copy, whose instruction
has more than one operand it may tie that dies there and never meets it,
is not joined yet: each such operand is put in the destination's
preference group, and when the walk reaches the destination it takes the
location of the operand whose location the destination's copies hint
first, then of the first form whose operand's location fits and is free.
the destination joins that operand's bundle and the form is recorded in
`Result.forms`, which the allocator writes into the round's form before the
rewrite, so the checker proves the form taken. a destination no option's
location fits names its choice in `Result.retie`, the round does not
settle, and from the next round the choice stands as selection chose it.

## The walk

the bundles are walked in start order, the bundle number breaking a tie.
the active set holds the assigned bundles live at the current position and
the inactive set those in a hole, each kept per location as an intrusive
list, with a count per location of the active bundles whose location shares
its storage, and two heaps, keyed by the end of each active bundle's current
segment and the start of each inactive bundle's next, that move a bundle
between them as the position passes. a location is free for a bundle when
no active bundle holds storage it shares, no inactive bundle holding such
storage meets the bundle, and no value of the location's own or of another
virtual register's pin holds such storage over the bundle.

## Groups of registers

a value of a group of registers, as a risc-v vector group under m2, is one
virtual register of the group's tuple class, whose location is one tuple
sharing storage with each of its members, so interference and eviction see
the whole group through the locations' sharing, and it is evicted, split,
untied and given values of its own as any other, since its class's moves,
spills and reloads carry it whole. a list's first member is the one value
of several locations: a bundle's span is the most registers any member's
list covers, and at a location it holds the registers of its class its span
covers from there, as a list of two from register 8 holds registers 8 and 9.
each of them is then busy, free and held as the bundle's own location is. a
location fits a bundle only when every register of its span exists, is
allowed and is of its classes. a bundle of a span past one is never
evicted, split, untied or given a value of its own, since no copy, spill or
reload carries a list, and a round that would do so is refused by type.

## Constraints

a location also conflicts with a bundle when an instruction of its members
would not stand against its row's register constraints with the bundle
there, every other operand at its bundle's location, at its pin while it
has none, or not chosen yet. a bundle no location of its class stands at is
refused, naming the instruction and its breach. a loop range tried in the
round that spills its carrier is asked against the instructions of its loop
alone, its carrier at the location tried there. one no free location stands
at refuses nothing and evicts nothing: its range is dead and its carrier
stays in pieces in the loop.

asking costs a walk of every constrained instruction of the bundle's members,
so a location is asked only where its answer can change the choice below: a
free location only when no free one of the same rank already stands, and,
with none free, a location only when its eviction costs less than the best
that stands so far. the locations left unasked are asked only when none
stands, to tell a split from a refusal. the choice is the one asking every
location would make.

## The choice of a location

a pinned bundle may take only its pin. any other takes the free location
its copies name, the location whose copies weigh most in all first, then
the earliest copy, then the lowest location. failing that it takes the location of a bundle of its
preference group the round has placed, the heaviest such bundle first, then
the lowest location: bundles a chain of copies joins form one group, which
is never one bundle, so its members interfere and spill apart, but each
prefers where the others went, so a copy whose ends are not adjacent in the
chain still has the same location at both. failing that it takes the lowest
location the group claims that no other bundle claims over it, so a value
copied on to a register through a chain of copies is made there. otherwise it takes the free
location of its class that costs the frame no save, trying the registers its instruction set prefers
(`mirl.machine.isa.Isa.preferred`, on RISC-V those most compressed forms can name) and then the rest by
number: one sharing storage with no
register the convention preserves, or only with ones the round has already
placed a bundle in, and among those one no bundle not yet placed claims
first: a bundle claims a register a copy of its members names, as a return's
value or a call's argument, and one it meets taking that register first
would leave its copy to stay. a free location some bundle of its preference group
is held from, as a call clobbers every register it does not preserve over a
member live across it, ranks below every other free location that costs
nothing and below the first that saves a preserved register the group may
share, since the member cannot follow it there and the copies between them
would stay. a free location that would make the frame save one more
preserved register is taken only when no free one costs nothing, the lowest
such first. one value made again, a frame address every write of which forms
one slot and displacement or a constant every write of it gives (`remade`),
not pinned and not yet carried in pieces, is weighed against that save first
(`place.remakes_cheaper`). carried in pieces it is formed anew at each run of
its reads, the reads of one block between two calls, and a read that is a
copy or that its tie consumes takes it formed in place, which saves the move.
kept, it is formed once at each write that forms it, and the frame saves and
restores the register. it is split where forming it again costs no more, as
where code that runs once reads it across a call, and keeps the register
where a loop over a call reads it each time round. a split bundle's copies'
location is taken only on the same terms. with none free,
the location whose conflicting bundles are
the least dense at their densest is found among those it stands at, the
lowest number breaking a tie, and those bundles are evicted. a location is
weighed so only where the current bundle is denser than the bundles there
and where giving them up costs less, over the positions the current one
covers, than giving up the current one (`place.outweighed`). density alone
lets a value of a short span push out a longer one that is read as often
there, and the longer one comes back in pieces that push out the next, until
every such value is at home. a bundle whose members each live only beside
one instruction, a half's own value or a piece one instruction alone reads,
frees no location when given up, so it takes the location whatever it costs
and is never evicted. otherwise the current bundle is split: a pinned
one's pins get values of their own, and any other is spilled, carried in
pieces in the next round. a bundle that can be neither placed nor split
refuses the function. an evicted or spilled bundle holds nothing for the
rest of the round, and the round's assignment stands only when nothing
was spilled or given a value of its own.

once the walk has placed everything and spilled nothing, each preserved
register is weighed against its save and restore (`scan.earn`, #1789). the
walk cannot ask this, as it places one bundle at a time and a register's save
is shared by every bundle placed there. what the register earns is the
weights of its bundles together, less the moves that stay because they are
kept: a copy to or from a register at another location. a copy whose two ends
share the location is dropped, and one the fuse stage joins with the row
beside it costs nothing, so neither counts. a register may be given up only
where every bundle in it can be carried in pieces that need no register of
their own, those no pin holds and whose every use is a copy, or that are
made again at each read (#1778), and where no
instruction writes it by name. where the frame saves registers two by two and
its code moves two of the class at once, the saves are counted in twos, with
the registers the frame saves whatever is allocated, as the link register of a
function that calls. there one register given up may save nothing and two
together save an instruction at each end. of each class those that earn least
are given up first, as many as cost least in all, and the next round carries
their bundles in pieces. every value spilled until then was spilled while
those bundles held their registers, so that round starts from this decision
alone and decides the rest again (`plan.restart`).
