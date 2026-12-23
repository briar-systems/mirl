# Fresh objects and parameter origins

fresh objects: the pointers a function holds to objects no other pointer reached when they were made, and the values
that never point into one

an origin is the result of a call whose callee promises a fresh pointer in it (`mirl.ir.function.Fact`), at the
members its promise names, a call of one result of exactly its signature's result type, so a call the abi
legalisation took apart into pieces is none. a result promised fresh at several pointers is an origin for each. the
promise is trusted, never checked. its pointer is nil or addresses an object no pointer that exists when the call
returns reaches, so until the function lets the pointer out (captures it) no value it reads or is given points into
that object but those formed from the pointer itself.

the walk follows the pointer through its uses. a value it reaches is the pointer exactly (a copy) or formed from it
(derived): the member of the result its path names, taken out by `extract`; a load of exactly its bytes from a slot
whose address never escapes, where one store alone writes any of those bytes, the store that put the pointer there,
and that store dominates the load, so the load reads the value the store wrote on its last run; and, derived, an
address formed from one by `ptr.add`, a member address or an element address. a use that only reads or writes memory
through it as an address lets nothing out. a member of a structure or an array other than the one the path names
holds other bytes, so taking it out lets nothing out, and so does a union member other than the path's whose uses
take out only members holding none of the pointer's bytes, through each member that holds some, as the split reads a
tag's payload past the pointer (`mirl.opt.split`). At a select or block parameter, any incoming origin is possible. An address stands on the first side of a promise only when every incoming path derives from its root. A mixed value therefore stands on neither side. A direct call can retain an argument, return a value derived from it, or use it only during the call. A returned origin is possible without proving identity. Unknown uses, including stores the slot analysis cannot follow, capture the pointer.

a held result (doc/analysis/proofs.md), the value an expanded call's result became, is an origin at the members its
proof names. where that value is itself the result of a call that promises the same pointer, the two are one origin,
which stands as the call's.

a value never points into an origin's object (is apart from it) when it is not reached from the origin and is
defined where no capture of the origin reaches: not after one in its block and in no block a path leaves a capturing
block for. a parameter of the function or of a block is defined at its block's start. whatever the value is, a load,
a call's result or a parameter, it was made where no pointer it could have been read from or been given held the
object's address, so it holds none. a value of a constant, or one no placed instruction or block defines, is apart
from nothing.

a parameter a promise's proof is of (`mirl.ir.function.Proof.root`, doc/analysis/proofs.md) is an origin as well, its
root: the walk follows it and its captures as it does a fresh pointer's, from the function's entry. a value definitely formed from the root stands on the first side. a value apart from the root stands on the second. a root names no object of its own: memory reached through it may be any memory the caller holds, so the
memory analysis takes no root for a fresh object's base (`copy_of`).

the facts are of values alone: which origin a value is a copy of and which origins it is apart from. each holds of
what the value is, so an edit that keeps every value's meaning keeps them, wherever it moves the instructions, and a
value made after them is unknown, a copy of nothing and apart from nothing. at most MOST origins are followed, the
rest none.
