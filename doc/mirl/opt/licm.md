[mirl](../README.md) / [opt](README.md) / **licm**

# mirl.opt.licm

loop invariant code motion: a computation whose operands all stand outside a
loop runs once before it instead of once per trip

loops are taken innermost first, so what leaves an inner loop may leave the
loop around it too. an instruction moves to the end of the loop's
preheader, the one block that enters the header from outside. a loop entered
from several blocks, or through a branch that decides between blocks, gets
one by giving every outside edge a block of its own to enter through, and a
loop whose header is the entry has no outside edge and stays as it is.

an instruction moves when it is plain, every operand is a constant, a value
defined outside the loop or the result of an instruction that moves, and its
row says it may:

- a row that is speculatable moves anywhere, since running it where its
  result is not needed is harmless.
- a row with no memory effect and stated traps moves only when no trap can
  happen where it now runs. a zero divisor, or a signed division overflow,
  is excluded by the value ranges at the end of every block that enters the
  loop, which hold in the preheader. a trap the ranges do not exclude, or
  one that is not a range fact such as a fault, lets the instruction move
  only when it stands in the header before any instruction that traps or
  writes and stays: the header runs on every entry to the loop, so the trap
  would have come first there anyway, in the same order with respect to
  everything observable. a fault may come first past a plain read that stays
  and whose one trap is a fault as well: the program still faults before
  anything observable, and only which of the two faults fires first changes,
  which mach does not promise, as an invalid dereference is the program's
  fault. a write, a call, any other trap and a read that is not plain end
  that prefix too. a row that states no trap and is not speculatable,
  such as an allocation, never moves.
- a call that reaches no memory beyond its callee's frame (`mirl.opt.instance.pure_call`), as a call of a pure
  function, moves anywhere where its declaration states it may neither trap nor run forever, and otherwise only
  from the header's prefix, by the rule above: equal arguments give an equal call, and the memory analysis reads
  it as touching nothing, so it ends no load's availability either. a call an argument of which may hold the
  address of a slot the loop marks (`slot.begin`, `slot.end`) stays, as a call that is given a slot's address stands
  where the slot is begun (the ir spec's storage rule), which the preheader need not be.
- a row that only reads memory states a fault, so it follows the header rule
  above, unless the memory analysis holds every byte it reads inside a
  global or a promised range on every entry (`memory.contained_at`), or every byte it reads, at an alignment that read
  states, was read by an instruction chosen to move before it
  (`memory.covered`). both proofs follow every pointer at each entry, not just the net offset. the earlier read
  runs ahead of it in the preheader and would fault there first. containment alone says nothing about alignment,
  so a load moved on that proof states only what its address proves. a load that unrolling copied past the header
  moves so, after the copy in the header. it moves only when the memory
  analysis shows that nothing in the loop that writes, orders or reaches
  anywhere may touch what it reads, a load whose place has no allocation
  known asked of every such instruction. a call, a fence, an atomic or a
  volatile access is such an instruction. a call is none of a load whose bytes nothing writes during the call
  (`memory.Place.fixed`), which leaves a loop that calls too, unless it reads an aggregate that is used whole
  (`mirl.opt.instance.whole`): each such use moves the bytes from memory to memory where it stands, and out of the loop
  the value would be held in registers over every call.

where the build asks for remarks, a load that stays only because a store of the loop may write what it reads is
given one (`mirl.target.remark.kept`): every operand stands outside the loop, the trap it states cannot happen
where it would move, and every instruction of the loop that may touch what it reads is a plain store that may
write some of its bytes, the first of them named (`memory.blocker`). the header prefix the remark reads is the one
the loop would have if every load so kept had moved. looking for remarks never changes what moves.

a volatile or kept instruction never moves, nor an ordered access. the
instruction keeps its own metadata record, and the records standing before it
stay with the instruction after it, so a record that reads its result keeps
reading it, since the result stands at every point it dominated. the pass
adds no branch that depends on a value, as a preheader branches
unconditionally, so it keeps constant time, and moving an instruction never
changes the secrecy of a value.

the analyses a loop reads are brought up to date for the loops after it from
the body's journal: moving instructions changes no edge, operand or value, so
the control flow analyses, addresses, fresh objects, ranges and memory stand
across it, and only a preheader changes the graph.

Source: [`src/opt/licm.mach`](../../../src/opt/licm.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LICM` | `Pass` | `Pass{...}` | the pass: it moves instructions between blocks and adds blocks only on edges that enter a loop, never to a back edge, dropping what each edit does not keep as it makes it, so what it holds when it ends is valid |

