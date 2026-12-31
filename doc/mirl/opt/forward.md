[mirl](../README.md) / [opt](README.md) / **forward**

# mirl.opt.forward

load elimination past common subexpressions: a load of the bytes a store on its one way in just wrote is the value
the store wrote

common subexpression elimination merges a load with an earlier load of the same place. this pass takes what it leaves:
a load whose bytes an earlier store wrote, with nothing between that may write any of them on any path, becomes the
stored value. the blocks are walked in reverse postorder, keeping the accesses whose bytes still hold what they stored
or loaded: a plain store or load of one sized place joins the list, and an instruction that may write a byte a listed
access covers ends that access's place in it, as the memory analysis places both (an access through no address, as a
call that may write, ends every one but those of a slot whose address never escapes, and an ordered access ends every
one). a copy (`mem.copy`) between two places at constant offsets of frame slots, of one stated size, holds after it
what the list held of the bytes it reads at the bytes it writes, each at the same distance into the copy (`through`),
since it moves those bytes unchanged. a copy whose every byte one listed access holds, of a scalar with no bit of its
bytes left out, becomes a store of that value (`carried`), so a value stored in one slot and copied to another place
goes there from its register, and the slot it came through is often read no more, which dead store elimination then
takes out. a load is taken when a listed access's place is exactly its own (`must`), the
value held is of the load's type and of its secrecy, and the type is a scalar: an integer, a float, a pointer or a
vector. a load no such access gives, whose bytes lie inside a listed store of an aggregate value, of no join, of a
secrecy the load's admits and of at most the bytes the function's row carries in registers (`call.reach`), is the
member of that value they are (`member_of`): a chain of `extract`s through the structure's or array's member holding
them and any union member whose own chain reaches them, down to a member of the load's type at its first byte, as a
tag returned whole is read case and payload, so its slot is never read. a wider value stays in its slot: read
through extracts it would be taken apart into its leaves, and a result returned by reference would no longer be
built in place where it is stored.

a plain, unobservable, non-coherent store of a value whose type fills every bit of its bytes (`scalars.fills`) is
dropped when the list already proves those exact bytes hold the identical bits (same SSA value, exact constant bit
words via `classify.same_constant`, or all-zero constant inside a zero-filled run), never via a comparison-inferred
value, and every byte of the store is proved writable at that point (either already written along every path without
an intervening write or ordered effect, or proved by `memory.writable` as a live private slot, a mutable parameter's
promised bytes, or a writable module global). any original load is kept untouched.

a fill of the byte zero (`mem.fill`) at a constant offset, of a stated size, joins the list as a run of zero bytes,
and a load inside a run is the zero of its type (`member_of`). a write that may reach some of a run's bytes leaves the
run those before the least offset it may start at and past the greatest it may end at, where the ranges bound it
(`spared`), so a field beside an array written at a variable index is still known. a block starts with the bytes every
edge into it leaves zero (`zeros`), with nothing to pass, since a zero needs no register. this is the record a
function clears and fills in part, which is not split where it is too large or its address is passed on.

a value crosses every edge forward: a value the branch ending its block tests equal to a constant (`eq` or `ne`
against one) crosses the edge that branch takes when they are equal, as that constant, since on that edge the bytes
hold the value and the value is the constant, and any other value crosses as itself (`arriving`). a value held so
across the blocks between lives in a register or, spilled, is loaded again from the very slot the store put it in,
which still holds it (`mirl.machine.alloc.stored`), so it costs no more than the load it replaces. each block keeps
its whole list, and each edge out of it takes what crosses that edge. a block starts from what the edges into it carry, when every edge into it leaves a block
the walk has already ended, and empty otherwise: a block a back edge enters starts empty, since the walk has not ended
that edge's source. every run of a block's first instruction comes straight from the terminator of one of its
predecessors, whose own effect that predecessor's walk has already applied, so no instruction runs between the end of
a predecessor and the start of the block, and an edge passes values, never memory. a block starts with a place an edge
carries where every other edge carries a value of exactly that place (`must`) with one type and one secrecy, or leaves
a `br`: on every path through an edge that carries one the bytes hold the value it carries. where every edge carries
one value the block takes it as it is. otherwise, where each edge carries a constant or none, a load the block reads
them by becomes a new parameter of the block, each edge passing the constant it carries, so on every path the
parameter is what the bytes hold, and edges that carry other values start the block without the place. an edge
that carries none passes a copy of the load made at the end of its source, just before the `br`, which reads the bytes
the load would read: this is taken only where the load runs straight from the block's start after instructions that
touch no memory, never trap and read only what is defined above the block or by each other, which are copied with it,
and slot markers, which are not, since none writes a byte the load reads (`leads`), so the copy runs on exactly the
paths the load ran on, and nothing between them writes the bytes. the parameter is made only when a load of that block
is taken, once per such place, so it lands where the test of the case reads it (`given`). the place's offset bounds
(`Place.starts`) are the hull of the predecessors' bounds, each true on the paths through its own predecessor, and
none where an edge carries no value. this is the copy of a call the inliner expands: each of its return blocks stores
the result's case into the slot the result is built in, as a constant, and branches to the block that continues the
caller, whose test of the case loads it straight back. the load becomes a parameter each return passes a constant, and
jump threading (`mirl.opt.thread`) takes each edge straight to the arm the constant decides. a return that hands on
the result of a call it makes leaves the case unknown, and passes it loaded again. where the expanded call is itself
the return of an outer expansion, its test of the case sends one arm on to the outer join, and on that arm the case is
the constant it was tested equal to, so the outer test takes a parameter too.

an aggregate is never forwarded, since no value of one is in hand: the aggregate legalisation holds it as its
leaves or in a slot of its own, and moves a load whose only use is a store from memory to memory. forwarding one
saves no access and gives the stored value a second use, so the copy that went from memory to memory becomes a
load of every leaf where the value is made, held, and spilled across each call, to the store and the use it was
forwarded to. that is the copy propagation of bytes through memory, which needs the bytes' source unwritten at
the new use, not a load replaced by a value already held.

the rule by which a load is left alone: it is volatile, ordered or kept, it loads an aggregate, no listed access
covers exactly its bytes (a wider or a narrower one, or one whose place only may be the same), the held value's
type or secrecy is not the load's, or the access is kept, volatile or ordered, since a kept write is a fixed fact
nothing forwards away.

it costs, per block, its instructions times the listed accesses each may alias (`mirl.opt.held`), and per edge into
a block entered from two or more, the list of the edge's source times the places the first edge carries. a block's
list is kept until every block that starts from it has. it grows a function by at most one copy of a load, and of the instructions before it, per
edge into a block per place a load of that block takes, since a place joins a block once and its load goes. each copy
stands in a block the walk has already ended, so no copy is walked or copied again within a run, and the pass runs as one
row of the schedule and as a follow-up of unroll and jam and of carrying, a fixed number of times (`mirl.pass.rows`). it reads the memory analysis (and through it ranges, loops, slots and
inductions) and the graph and dominance, for the reverse postorder. it removes a load, which can change when a
function's memory traffic happens, so it is held to no constant-time proof of its own and breaks constant time: every
function that requires it is skipped.

Source: [`src/opt/forward.mach`](../../../src/opt/forward.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FORWARD` | `Pass` | `Pass{...}` | the pass: it removes loads in place, adds a parameter to a block and an argument to each edge into it, and changes no edge |

