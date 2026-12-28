[mirl](../../README.md) / [target](../README.md) / [register](README.md) / **family**

# mirl.target.register.family

the register family: the targets whose values live in registers the
pipeline allocates, whose control is unstructured, whose addresses are
physical and which evaluate in registers

its build is the register machine of mirl.target.register.machine, and its
back end is mirl.machine.compile, handed the registry of the sets the family
carries, mirl.target.register.isa. its rows run after the neutral prefix,
which promotes, so every row here sees values in place of the memory the front
end lowered locals to. an aggregate value is taken apart into its scalars
first, and again after the abi legalisation places the calls. a vector is
split into the pieces the build's units hold and taken lane by lane where no
unit computes an operation next, and again after the abi legalisation places
the calls, so every legalisation of types after it sees only the vectors a
unit holds and computes and the scalars of the rest. the slots those four
leave loaded and stored leaf by leaf, as the whole loads and stores of an
aggregate became, are split and promoted after them, as the prefix promotes
the front end's, so no leaf moves through a slot promotion can take out, and
the stores left of a member and of the padding zeroed beside it are joined
(`mirl.opt.merge`), as are the word moves (`mirl.opt.pack`). a
float of a format the build holds no unit for is computed in a wider one it
holds first, so the helpers and every legalisation after see only the formats
the build holds and the integers of the encodings. what the target has no
instruction for among divisions, multiplies, conversions, copies and fills
becomes a call of a helper first, and a division whose hardware does not trap
is given its tests, at the widths the source states, so the helpers' calls and
entries are lowered with every other and their bodies legalised as any
function. a conversion of a float to an integer is bounded next where the
target's conversion does not saturate as the ir's does, so only a conversion
the helpers left is, and the vectors, selects and integers it makes are
legalised with every other. a target whose default row bridges to another
convention's code, as arm64ec's to x64's, makes its thunks and the checks of
its indirect calls next, so the abi legalisation places their calls and
entries with every other. calls, entries and returns are lowered to the
convention's pieces next, before any legalisation of types, which leaves piece
form alone. the abi legalisation runs after the helpers, since every call they
make and every helper entry is lowered with the rest, so a copy it makes past
the bound the target has no instruction for calls the copy helper it delivers
itself, and lowers that call and the helper's entry with every other. after
the aggregates and vectors that pass places are taken apart, the
reinterpretations into a float of a format the build holds no unit for that
the three of them make to meet its encoding are taken out, so no later pass
sees one. the float operations a format has no native form of are stood in for
next, ahead of the integer legalisations, which widen and split the integers
the stand ins are made of as any other. an access below its type's alignment,
on a target that carries out none, is made of the accesses its alignment
admits next, ahead of the integer legalisations too, which split and widen the
integer it joins its pieces into. integers wider than the target computes at
are split into words next, so every pass after it optimises the words, and
narrow arithmetic is widened after that, a condition the splitting joins from
the carries of a sum of more than two words included, since no set here need
select an operation on one bit (`mirl.target.capability.Single`), so every
pass after it sees the extensions and truncations it leaves and folds the ones
of constants. the splitting reads a wide value at a call, an entry or a return
as the abi legalisation leaves it, in register pieces, so that legalisation
runs ahead of it. the multiply forms follow, since the split product they
build is made of shifts, then the shift bounding, which marks every shift
whose count is below its width and rebuilds every other around a count that
is, both ahead of the optimisations so those fold, share and take out what the
two make. the neutral optimisations run again next over the legal ir, each the
row of the neutral schedule named here, in its order: folding, algebraic
simplification, the bits no reader demands, the call effects,
common subexpression elimination, the
forming of an address computed as an integer as steps from a base
(`mirl.opt.based`) and dead code removal, which takes out what they and the
legalisations replaced, then the
forming again of each address step at the accesses of other blocks that read
it (`mirl.opt.sink`), past the last merging, which would undo it, then
constant hoisting, which carries through each loop the constants the
legalisations made in it, ahead of the pool so a pooled one is loaded where
the loop is entered. none moves an instruction, so none crosses a timing
switch, and sinking and hoisting skip every constant-time function. the float
constants a target loads follow, after every pass that makes or folds a
constant, and the shift bounding runs again, which marks the shifts the
optimisations made, as algebraic simplification makes a product by a power of
two a shift, and rebuilds any whose count they left unproven, so every shift
selection reads carries a mark that holds. the stale rule's row runs after
them all, where the frame accesses are those the emitter walks
(`mirl.ct.fresh`). a register machine's control is free, so it runs no
structurizer. each of the family's own rows verifies when it changed
something. a constant-time function switches the timing mode its set has on
around its code first, before any legalisation, so the switch is legalised
with the rest and the helpers delivered after it switch nothing. a state value
a constant-time function's code needs and the target's system does not
establish, as aarch64's nep=off, is switched to after the helpers and bridges
are delivered, so a delivered constant-time helper switches it for its own
code where that code needs it. it lists the inline assembly row, which masc
reads in the sets of register machines, as the wasm family lists it for the
block it reads, so a target of another family refuses one by declaration

Source: [`src/target/register/family.mach`](../../../../src/target/register/family.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FAMILY` | `Family` | `Family{...}` | the register family |

