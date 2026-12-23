[mirl](../README.md) / [legal](README.md) / **aggregate**

# mirl.legal.aggregate

aggregate values taken apart into the scalars they hold, so selection never
meets one

a structure, an array or a union held as a value is its leaves: each scalar
member at its byte offset, through every structure and array it is nested
in, and a union's bytes as integers of the widest word its alignment allows,
since its members overlap. a leaf is an integer, a float, a pointer or a
vector, each a value of its own from then on.

- a load is a load of each leaf at its offset, and a store a store of each,
  with the access's flags on every one. a store that is neither volatile nor
  kept also writes zero over the bytes no leaf holds, its padding, so it
  writes every byte of its type as the store it replaces did, and a slot it
  writes is never read stale through its padding (`mirl.pass.analysis.slots`).
- `extract` is the member's leaves, the one value of a scalar member, and
  `insert` the aggregate's leaves with the member's replaced. a union member
  has no run of the union's words: each of its leaves is read out of the
  words that hold its bytes, shifted down, cut and joined, and an `insert`
  of one makes each word of the member's leaves in it, moved to their places,
  the bytes past the member another member holds kept from the old word and
  the union's padding, which no member holds, zero. a select is a
  select of each leaf on its condition, and a block parameter one parameter
  per leaf, every edge passing the leaves of its argument.
- a constant's leaves are its members' constants, a run of bytes' each byte,
  and zero a zero of each.
- a store of a load whose only use it is, with nothing that writes memory
  between them in their block, moves the bytes from memory to memory, and a
  store of zero fills them. either is made of the widest words each address's
  alignment allows up to the target's bound of moves, and past it is one
  `mem.copy` or `mem.fill`, but in a function that requires constant time
  on a target with no instruction for it (mirl.transform.moves). volatile and
  kept accesses keep their leaves.
- a `mem.copy` or `mem.fill` the front end made, of a constant length and,
  for a fill, a constant byte, is made of the same word moves where the
  same rule admits them, and stays whole otherwise. a volatile or kept one stays
  whole. so a small aggregate copied through memory is never a block move.
- a value is taken apart exactly when its type is no wider than the
  function's row carries one value in registers (`mirl.target.abi.call.reach`),
  the rule forwarding reads too (`mirl.opt.forward`), so a value a call
  returns by reference or passes on the stack is never split. a wider value
  is large, and is held in a stack slot of its own rather than taken apart,
  as one of more than MOST leaves is under a row that states no reach. the slot is written only
  where the value is made: a load's bytes copied in, a select's word by
  word on its condition, an insert's chain built once, the bytes of the
  aggregate it starts from that no member covers and then each member, and
  a store an insert's chain is the one use of builds it in place, a
  constant's zeroed and written at the head of the
  entry, a value the abi legalisation places stored whole, and a block
  parameter's copied in at the head of its block from the slot whose
  address each edge passes, through a second slot each where the block has
  more than one, so an edge passing one for another reads what the block
  was entered with. an `extract` of a large member is the address of its
  bytes in its aggregate's slot. a store copies the slot's bytes, an
  argument or a returned value is loaded whole from it for the abi
  legalisation, and a member that is not large is read out of it. so every
  aggregate value valid ir holds is taken apart or held, whatever pass
  formed it, and none ahead of this one bounds what it forms.
  each slot is begun where its value is made and ended past the value's
  last access on every path (`spanned`), so the frame shares the slots of
  values not live at once. a slot whose address an edge passes or whose
  range cannot be closed on every path keeps no markers and lasts the whole
  function, as a constant's does.
- an `extract` of a scalar member is replaced by the leaf it reads, and
  the leaves held for an aggregate built of it hold that leaf, so the visit,
  which takes blocks in their order and not as they dominate one another,
  never leaves a read of an extract it takes out.

the pass runs twice in a register family's schedule. first ahead of the
abi legalisation: a value it places, at the entry, a call or a return, is
left whole for it: a store of one stays whole, any other read of a parameter
or a call's result not marked secret takes its leaves out of it by `extract`
where its type is made of leaves an `extract` chain reaches
(mirl.legal.leaves) and reads them from a stack slot it is stored to
otherwise, and an argument or a returned value built of leaves is stored leaf
by leaf to a slot and loaded whole for the call or return to read. it runs
again after the abi legalisation, which builds a value that arrives in pieces
each holding its leaves whole by `insert`, and reads and writes the rest
through memory, with chains, loads and stores the second run takes apart. a bulk operation either
run makes is native or a loop the bulk legalisation makes after both
(mirl.legal.bulk). in the second a leaf of a format the build holds no unit
for moves as its encoding, reinterpreted, since the half precision
legalisation has run.

a record that reads an aggregate value the pass takes out reads each leaf as
a piece of the variable at the leaf's bits, so a variable bound to an
aggregate stays available through the split.

nothing made branches or reads a value to decide, so the pass keeps constant
time, and every leaf of a secret value is secret.

Source: [`src/legal/aggregate.mach`](../../../src/legal/aggregate.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AGGREGATES` | `Pass` | `Pass{...}` | the passes: each adds instructions and block parameters, removes what it takes apart and never touches an edge's target or a block |
| `PLACED_AGGREGATES` | `Pass` | `Pass{...}` |  |

