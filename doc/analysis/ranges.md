# Ranges

whether two runs of bytes can overlap, read from how their addresses are
formed, and the orders a copy between them may run in

an address is a root and the steps past it, as `mirl.target.steps` reads
them: a `ptr.add`, and the typed rows of a member and an element the address
legalisation folds into one, each moving it by a distance wrapped at the
pointer's width. every reading here takes that one owner, so where an
address is formed from and whether a slot's address leaves it agree on
every ir, open or legalised. a stack slot or a defined
global is storage of its own, which no other slot or global overlaps. a slot
whose address only ever reaches the memory it addresses, as the address of
a load, a store, a copy or a fill or the base of an address past it that
does the same, or as the operand of a marker of its storage, which keeps no
address, goes nowhere a pointer could be made from, so only an
address formed from that slot reaches it. a copy gives its destination the
bytes its source held before it: the passes that lower one may copy in
either order where the two runs cannot overlap, from the lowest byte up
where the destination starts at or below the source, and from the highest
down where it starts at or above it.

what is read here is the ir alone. a run counts as apart from another only
by one of these, so where none of them holds the runs may overlap:

- both are one root, or one slot or global, at known offsets, whose
  distance orders them.
- they are two slots or defined globals, at known offsets, each run inside
  its own storage.
- one is a slot no address leaves, and the other's root is something else.
- one is a slot and the other's root is a parameter of the function, which
  its caller made before any slot of this call existed.
- one is a slot and the other the place of a parameter in the argument area,
  which the convention lays in the caller's frame.
