# Slot promotion

promotion of stack slots to values

a slot whose address is only loaded from and stored to at the slot's own
type holds one value at a time, so the memory is replaced by the value that
reaches each load. a load or store at another integer, float or pointer type
of the same bits, each float of a format the build holds a unit for and each
pointer an address of a target that addresses memory physically, moves the same
bits, as a fill legalised as integer words into a slot read as floats does,
so it is taken as an access of the slot reinterpreted (`mirl.transform.scalar`). an i1
in memory is one byte holding 0 or 1, so a load or store of an i1 in a slot
of an integer of eight bits moves that byte too, the byte taken as the i1 by
its truncation and the i1 as the byte by its zero extension. the
values are held at the type every load reads where all agree, so a value
reaches its loads as itself, and at the slot's type otherwise. a stored
integer zero is the zero of that type, and any other value of another type
is reinterpreted ahead of its store, as the value reaching a load of another
type is ahead of the load. a value that is itself such a reinterpretation is
taken back as what it was made from, so a pointer stays the pointer it was,
with what is known of the memory it reaches. a vector is taken at its own type
alone. a fill of the byte zero over the whole slot from its
address, as a frontend zeroes a vector it declares, is a store of the zero
of the slot's type, its byte's secrecy the stored value's. a fill of any
other byte or of part of the slot keeps it in memory, as splitting does, and
so does a fill of a slot whose size the layout leaves unstated. a value
merged where paths join becomes a block parameter at the dominance frontier
of the blocks that store, in the blocks where the slot is read. a load that
no store reaches gives a zero of the slot's type, and so does one a `slot.begin` of it or a store of the constant
`unspecified` reaches, each leaving the slot holding no defined value, of which the zero is one. a slot with debug
bindings keeps them as value records: one where each store stood, one at the entry of each parameter's block reading
the parameter, and an unavailable one where the slot was made.

a slot that a kept or volatile access touches stays in memory, so a kept
store or fill into it is never taken away. a `slot.end` is neither a load nor
a store of it, and goes with the slot.

where the build carries no variable pointer (mirl.target.basis.variable),
a slot of a pointer type is promoted only when every load has a pointer a
store left, since no other pointer stands. one that cannot be stays in
memory. the pointers it merges where paths join become block parameters
like any value's, which the target's legalisation of merged pointers
(`mirl.legal.merges`) takes out.

the walk is the optimisation's, over every slot of a scalar, pointer or
vector type, and a legalisation's, over the slots of a pointer type alone
where the build carries no variable pointer, which refuses a slot it cannot
take out, naming the slot and why.

the function's dominance, the per-block marks and each instruction's
position in its block are made once for the walk, and each slot is taken in
turn. a slot that stays is tried again after a round that promoted another,
since that promotion may have taken out the store of its address, as a
slot holding the address of another does, so which slots are taken does not
depend on their order. the legalisation refuses the first slot that still
stays once a round promotes none. the work for one slot is bounded by its own loads and stores, the blocks
that touch it, where it is live and where its parameters go, never by the
size of the function or of a block: its accesses are put in program order by
sorting them on their block's rank and their position, and a mark holds the
serial of the slot that set it, so no slot clears another's.

it changes no branch and no address, so it keeps constant time.
