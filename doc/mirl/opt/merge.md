[mirl](../README.md) / [opt](README.md) / **merge**

# mirl.opt.merge

the merging of narrow stores: adjacent stores of integer constants a block makes one after another become the
fewest stores of the widest integers that hold them

a front end writes an initialised array or record member by member, as `[8]u8{0, 0, 0, 0, 0, 0, 0, 0}` is eight
byte stores of zero. this pass makes such a run the stores of the widest integers its bytes and their alignment
allow, no wider than the word, each the constant its bytes join to in the target's byte order, where that constant
is one every target forms cheaply (`reached`). it is the twin of the coalescing of narrow loads
(`mirl.opt.coalesce`).

the legalisations make such runs too: the padding of a tag or a record written whole is zeroed beside the members it
lies between, which the abi and the aggregates legalisations (`mirl.legal.abi`, `mirl.legal.aggregate`) store one by
one. a family runs the pass again past them (`REMERGE`), where a merged store may take one value that is no constant
as well: the value zero extended to the store's width, moved up to its bytes, with the constants joined by `or`, as a
tag's case byte and the padding after it are the byte zero extended. it is made where the operations that form it
are fewer than the stores it takes, so no merge makes more instructions than it removes. the front end's code gets
none, as a store of a value is one the pass that makes vectors of the stores of a block (`mirl.opt.pack`) may take
with its neighbours, and it has run by then.

a run is the plain stores, none volatile, kept or coherent, of integers of whole bytes, constants or, in the later
run, values that are not secret, that follow one another in a block with nothing between them that reads, writes or
orders memory, as the memory analysis states each instruction (`memory.effect_of`), or that the program may stop at
(`mirl.opt.instance.may_stop`), and that the analysis places at one base and one offset form within `SPAN` bytes of
the first, no two writing the same byte. a merged store takes the bytes of whole stores of the run, and stands where
the last of them stood, so every address it reads is made before it and nothing between reads the bytes it moves
later. every merged store stands ahead of that last store, so the stores it takes go only once each store of the run
is made. it is made at a width where the bytes are known aligned to it: by the alignment the analysis places the
first store at (`memory.place_align`), by the one a store it takes states, or by a slot that states its alignment,
which the pass raises to the width where the bytes lie at a multiple of it in the slot, since the frame lays out its
slots, or misaligned where the target carries out a misaligned access as one access (`Target.misaligned` and
`Bytes.unaligned`). it states the alignment its address has, and is public where every store it takes is. it removes
stores, which changes when a function's memory traffic happens, so it breaks constant time and every function that
requires it is skipped. it costs one walk of each block, and per run at most `SPAN` bytes either side of its first
store.

Source: [`src/opt/merge.mach`](../../../src/opt/merge.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MERGE` | `Pass` | `Pass{...}` | the pass: it adds the merged stores in place of the ones it takes, and changes no edge |
| `REMERGE` | `Pass` | `Pass{...}` | the pass a family runs after its legalisations, whose merged stores may take one value beside the constants |

