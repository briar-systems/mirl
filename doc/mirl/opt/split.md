[mirl](../README.md) / [opt](README.md) / **split**

# mirl.opt.split

scalar replacement of aggregates: a stack slot is taken apart into one slot per piece of it its accesses reach, which
promotion then takes out of memory one by one

the parts are the slots analysis's (`mirl.pass.analysis.slots`): the runs between the first and one past the last
byte of every access a slot's accesses make. a slot is split when its address never escapes, no secret offset moves
it, no kept or volatile access touches it, the layout states its size, its accesses cut it into more than one part or
into one part short of the whole slot, and every access of it is a load, a store, a fill or a copy at a constant
offset whose bytes run from one cut to another, with no frame extent stated.

a copy between two slots moves pieces only where both are cut alike over it, so a slot is also cut where a copy the
target makes in word moves carries a cut of another slot into it (`mirl.opt.split.cuts`), which takes apart a slot
its own accesses leave in one part. a longer copy is one bulk operation and carries none, since it would become a move
of each piece. a slot its own cuts leave whole carries none either. the slots copies tie together take the cuts
carried between them all together, where each of them can be taken apart by them and every copy between two of them
then reaches like pieces, and are otherwise taken apart by the cuts of their own accesses alone. so no carried cut
leaves a slot whole that its own cuts take apart.

a slot every access of which is a load or a store of one part is taken apart by its parts, as it always was: each
part an access reaches becomes a slot of the type of the first access of it. any other slot, one a load or a store of
several parts, a fill or a copy reaches, is taken apart by its type into pieces, so each such access becomes one per
piece. the slot's type is walked from the whole down: a structure that crosses a cut is walked member by member and
an array that crosses one element by element, at the elements a cut starts or falls in. a part some load or store of
one part reaches is one piece, the outermost member or element whose bytes it is exactly, the one of the type of the
first such access where several are, and where no member or element is it, a piece of that access's type no access
of several parts may reach. a part a load or store of several parts reaches is the members it holds, through every
structure, an array, a union, a vector or a scalar each one piece, and the padding between them none. any other part,
which only fills and copies reach, is one piece where one member or element is exactly its bytes, the outermost.
where none is, it is one piece of its bytes where the target's addressing is physical and a copy of those bytes is
one bulk operation rather than word moves (`mirl.transform.moves`), so a fill or a copy of it stays one bulk operation
however many members it holds. otherwise it is the outermost members it holds, a structure among them one piece,
which a copy moves in no more accesses than its bytes take and promotion may take. so the pieces a part holds are
never more than the program's own members, and the slot is left whole where a part of no load or store of one part
holds only some elements of an array, or only some bytes of a member that is no structure.

where the target's addressing is physical, a union that crosses a cut, or that a load or store of several parts
reaches within one part, is walked in bands: from its narrowest member whose end is a cut to its widest, each member
for the bytes past the members narrower than it, so each part of the union is reached through the member whose band
it lies in. a store takes each piece out of its value through its band's member, and a load builds the union from
its widest band down, since an insert of a member writes the member's bytes and keeps those past it. a union value
holds every byte some member's scalar holds, and none of its padding, so the slot is left whole where a byte of a
band some member holds lies in no piece of a type every byte of which a scalar holds, or a member ends past the last
band, unless every part of the union is reached by a load or store of that one part, each part then a piece of its
own as above. a union that starts inside a part and lies in that one part is walked through a member as wide as it
every byte of which a scalar holds, which holds every byte any member does, and the slot is left whole where it has
none. a part a load or store of one part reaches is
the outermost member whose bytes it is exactly through a union too, any member as wide as the union.

a piece that is a scalar, a pointer or a vector is one promotion may take, and is moved as a value. any other piece is
a memory object of its own, and is moved as bytes.

- a load or store of one part keeps its access and takes the piece's slot as its address.
- a load or store of several parts is of the member or element of the slot's type its bytes are, at that type, and
  each piece in it a member of that one, one promotion may take: a load is a load of each piece built into its value
  by `insert` from a zero of it, and a store a store of each piece taken out of its value by `extract`. the slot is
  left whole where the value holds more pieces than the aggregates legalisation takes apart (`mirl.legal.aggregate`,
  MOST), which would hold the value in memory again, and where its bytes are moved as one bulk operation rather than
  word moves (`mirl.transform.moves`), as a value loaded only to be stored elsewhere is moved whole in fewer
  instructions than its pieces are one by one.
- a fill of the byte zero is a store of a zero of each piece moved as a value, and a fill of every other piece. the
  slot is left whole by a fill of any other byte.
- a copy is of the member or element of the slot's type its bytes are, every piece in it a member of that one or the
  bytes of a part, and is a load of each piece moved as a value and a store of it, and a copy of every other piece.
  the other address is the piece's offset past it where the target's addressing is physical, as the bytes the copy
  moves are, and is stepped to each piece by `ptr.member` and `ptr.index` through the same members where it is
  logical, so the copy reads and writes that memory as the slot's type lays it out. a copy whose two addresses both
  reach slots the pass takes apart moves each piece from one piece's slot to the other's, and both are left whole
  where their pieces over the copy are still not alike. a copy whose two addresses reach one slot leaves it whole,
  since its ranges may overlap.

the padding of a slot taken apart, between its pieces and inside those moved as values, is written by nothing and
read by nothing. no piece reads it: a load of several parts gives a value, which holds no padding. only a copy out of
the slot moves bytes the program can read, so the slot is left whole where a copy out of it moves a byte no piece
holds, padding between pieces, or a byte of a piece moved as a value that none of its scalars holds: padding inside a
vector, or the bits of a scalar narrower than its bytes.

a piece moved as a value holds only the bits of its type, and a load of one part may read its bytes at another type,
as an i1 member read as an i8. a store of several parts writes each member at its own type, as the store it stands
for does, but a fill or a copy into the slot wrote every byte, so the slot is left whole where a fill or a copy in
reaches a piece some byte of which no bit of its type holds and a load of one part reads it at another type. a load
of several parts, and a load of one part at the piece's own type, read only the bits its type holds either way.

the taking apart by type makes accesses of the types the slot's type holds, which the legalisations take away from a
target that lacks them. it runs ahead of them, and the run a family makes after them (`RESPLIT`) takes apart only
a slot every access of which is a load or a store of one part, which makes no access of a type not made before, or
a slot only loads and stores reach, by nesting. the legalisations leave such a slot as words over narrower stores,
as a tag's case byte stored and the whole copied out as words is, which keeps it in memory, and a load of a word
over a narrower store just made stalls the store's forwarding. its pieces are the runs no load or store as wide as
the word or narrower crosses a cut within, so each such access lies within one piece, cut at the word's multiples
within a wider one unless it is exactly a part no access crosses into, and a wider one is exactly a run of pieces or
the slot is left whole. a run of a width that is no power of two, as a word copied out across two fields makes, is
widened to the smallest power of two aligned to itself that holds it, taking in the runs it holds, where that lies
in the slot, is no wider than the word and cuts no run, since the bytes it gains no access reaches. a piece some access reaches that is not exactly it is an integer of its
bytes, a power of two no wider than the word, and every access reaching it an integer of exactly its bytes, or
within it a pointer or a float taken as one (`mirl.transform.scalar`), that is public, with no secret mark. any other piece is of the type of the first access of it, as a part is. a load within
a piece is the piece shifted down and truncated, a store within one the piece loaded, the access's bits cleared and
its value widened and shifted into them, and stored, by the target's byte order, and a load or store of a run of
pieces one of each joined or taken apart likewise. every access of such a piece is then of the piece's type, so
promotion takes it out of memory, its load ahead of the first store within it included, since the piece is public.
that load counts as no read of the piece (`Piece.read`). each access made states the flags of the access it stands
for, and its public flag only where every access of the piece states it.

each piece becomes a slot of its type ahead of the slot it comes from, aligned as its offset in the slot allows,
stating as public the bytes of the piece its slot stated public, or nothing where its slot stated nothing, and binding
the variables its slot binds with the piece's bits as the part it holds. each marker of where the slot's storage
begins or ends (`slot.begin`, `slot.end`) is made again at its point for every piece's slot and taken out, so each
piece's storage lasts exactly where its slot's did, and dead code removal takes the old slot and the address
arithmetic that reached it. a slot the pass leaves whole is exactly as it was.

no branch, address or offset is made from a value, every access made states what the access it stands for states,
the public and coherent flags and the secrecy mark, a kept or volatile access is never touched (rule 3), and a secret byte of a
piece stays secret in the piece's slot, so it keeps constant time.

cost: one scan of the body's accesses, each address traced back through its moves, a walk of each slot's type over
the members and elements its cuts reach and the members of the structures they cross where a load or store of
several parts reaches them, a search of the cuts per access, and one rewrite of each access, whose instructions grow
with the pieces it reaches. a slot a copy carries a cut into is walked a second time and no more.

Source: [`src/opt/split.mach`](../../../src/opt/split.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SPLIT` | `Pass` | `Pass{...}` | the pass: it adds and rewrites instructions within their blocks, never an edge |
| `RESPLIT` | `Pass` | `Pass{...}` | the pass a family runs after its legalisations, which takes apart only a slot every access of which is a load or a store of one part |

