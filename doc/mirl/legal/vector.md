[mirl](../README.md) / [legal](README.md) / **vector**

# mirl.legal.vector

vectors legalised to what the target holds: split into the pieces its units
hold, and taken lane by lane where no unit computes an operation

mach's vectors are explicit, so a vector type and every operation on one is
legal in the ir on every target, and this pass makes each one what the build
can hold and compute. it reads the target's vector units and nothing of its
identity: the widths and lane types each unit packs under its condition, the
masks it holds and the operations it computes over packed lanes, each at the
lane types and under the condition its rows state (`capability.Unit`). a
vector type a unit holds whole stays one value, and any other splits by
`mirl.target.vector.split` into the pieces a unit holds and scalars of the
lane type, as `mirl.legal.vector.lanes` lays it out, so a scalable unit
splits by the least width the build binds its quantity to, a length-agnostic
one takes no fixed-length vector, an odd count leaves a remainder that splits
again, and a mask, a vector of conditions, splits where its unit holds masks
and goes lane by lane where none does.

- a lanewise operation, a comparison giving its mask, a select by one, a
  conversion that widens or narrows its lanes and an overflow form giving
  its flags among them, runs over the runs of the type with the widest lane
  it reads or gives, of two as wide the one of more runs, each run packed where a unit computes the operation at
  its lane types and holds that many lanes of each, and lane by lane
  otherwise. what it reads it cuts from its operands' parts, and its results
  are the runs it made, put together where the result is held whole. what
  decides is the operation and its lane types alone, never what a value
  holds, as a shift's count being one in every lane, so an optimised and
  an unoptimised build pack the same operations. ahead of the half precision
  legalisation a lane of a format the build holds no unit for is asked of as
  that legalisation computes it, so a run whose widenings, operation and
  narrowing are all packed stays whole for it (`mirl.target.lowered`).
- a comparison whose mask no unit holds and whose one reader is the sign
  extension of the mask to integer lanes as wide as those compared, the
  language's mask of all ones and zeros, is legalised with that reader as
  one operation over the runs of the type compared: each run packed where a
  unit that widens its masks states the comparison, as the comparison and
  the extension of that run, which selection covers as one, and lane by
  lane otherwise. a run of lanes compared in a wider format extends its mask
  to integer lanes as wide as that format and truncates them. where both are
  held whole and packed at one width they stay as they are.
- a reduction combines the reductions of its packed runs, and the lanes of
  any other, by its scalar operation, a minimum or maximum of integers by a
  comparison and a select. a sequential one combines lane after lane from the
  first, its first run reduced packed where it starts the vector, so its
  order is kept. a sequential float sum or product is its reassociable
  counterpart where the function permits float reassociation, read off its
  relaxations (`mirl.ir.function.relaxations`) and not off whether a pass rewrote it.
- a splat, a build, an extract, an insert and a shuffle read and make runs,
  each packed where one unit computes it and holds each vector it reads and
  gives at its own count, and otherwise taken lane by lane, a held vector
  put together from its lanes by a splat and inserts where no unit builds
  it and one splats and inserts, and otherwise through a stack slot. a
  shuffle of a held vector with itself taking its low or its high half in
  order, and one putting two halves together in order, stay as they stand
  where the build states that vector's halves (`Unit.halves`), and a run that
  is such a half of a held piece is cut by that shuffle.
- a run of a shuffle that is no lanes in order is shuffles of the pieces of
  the operands it reads, a piece being the largest vector of them a unit
  shuffles: one of the one or two pieces it reads, and one more for each
  further piece, with what is put together so far. a run no unit shuffles
  whole is its halves put together. a run that reads more pieces than half
  its lanes is taken lane by lane, as an extract and an insert each cost no
  more there.
- a load or a store is one access per run at the run's offset, lanes packed
  in memory, each carrying the access's flags, the last store in the place
  of the one it splits so a kept store stays kept. A lane of a
  float format the build holds no unit for is read and written as its
  encoding, reinterpreted, since the half precision legalisation has run.
- a reinterpretation of a split vector as a split vector whose every run is
  the bytes of one part of the operand is each part reinterpreted as that
  run. any other goes through a stack slot of the operand's type: it is
  stored by its parts and the result loaded by its runs. one between a held
  vector and an integer wider than the target computes at goes through the
  slot too, so the wide integer legalisation splits the integer's access
  into words and makes no lane operation. a vector of
  conditions packs one bit per lane, lane 0 lowest, so one is made into or
  read from the integer of that many bits, which goes through the slot where
  the other side is no integer.
- a block parameter is one parameter per run of its type, and every edge
  into it passes the runs of its argument.
- a constant is its runs.

the first run, ahead of the helpers and every other legalisation of types,
keeps a vector at a function's boundary whole: an entry parameter and a
call's result are read by a shuffle or an extract of it as it stands, and a
call's argument or a return's value is put together through a slot. the abi
legalisation places each in its pieces, and the run after it takes apart
what that leaves, refusing a vector no unit holds that is still at a
boundary. everything made reads as the instruction it stands in for, its
location, scope and secrecy, a slot is read and written at offsets the type
fixes, and nothing branches or reads a value to decide anything, so the
pass keeps constant time.

a lanewise operation or a reduction of the source the first run takes lane
by lane, in whole or in part, is given as a warning
(`mirl.target.warning.Scalarized`) in every build, with its location where
it carries one, and with why: a unit holds the lanes and none the build meets
computes it, no unit holds some of its lanes, or the build meets no unit at
all. a comparison legalised with its mask's widening is named as the
comparison, at the type it compares, which is what the source wrote. an
operation the abi legalisation made, which the second run takes, is none. the
warning observes the rewrite and changes none of it.

it refuses four things, each by its own reason. a vector no unit holds at an
entry, a call or a return after the abi legalisation. a vector no unit holds
that an atomic, an inline block, a target op or an aggregate member reads or
gives, which no legalisation takes apart. a reinterpretation of a vector on a
target whose bytes are big endian, where memory would not put lane 0 in the
low bits. a reinterpretation of a vector of conditions wider than the widest
integer.

Source: [`src/legal/vector.mach`](../../../src/legal/vector.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `VECTORS` | `Pass` | `Pass{...}` | the passes: each adds and removes instructions and block parameters and never touches an edge's target or a block |
| `PLACED_VECTORS` | `Pass` | `Pass{...}` |  |

