[mirl](../README.md) / [opt](README.md) / **dse**

# mirl.opt.dse

dead store elimination: a store whose bytes a later store of its block writes again, with nothing between that may
read them, is removed, and so is one into a slot whose address never escapes that nothing reads on any path before
a loop overwrites it in full, the slot's storage ends or the function returns

the blocks are walked one at a time in order, keeping the stores whose bytes nothing has read since: a store joins
the list, and an instruction that may read a byte a listed store wrote takes that store off it, as the memory
analysis places both (an access through no address that reads, as a call, takes off every one but those of a slot
whose address never escapes, and an ordered access takes off every one). an instruction the program may stop at
(`mirl.opt.instance.may_stop`) takes off every one but those of such a slot too, since memory then holds what was
written before it. a plain store whose place is exactly a listed store's (`must`) ends that store, which goes. a fill
or a copy of a known length joins the list as a store does, a copy past reading what it copies, and a listed write of
at most `TRACKED` bytes also goes once later plain stores, fills and copies have written every byte of it between
them, each lying within it at a known offset (`memory.lies_in`), as a zeroed array then stored element by element is.
where the block ends in a return, every listed store into a slot whose address never escapes goes too, since nothing
can read that slot once the function has returned.

across blocks, a slot whose address never escapes is reached only by accesses whose address is formed from it
(`mirl.pass.analysis.slots`). the memory analysis places such an access in the slot, or, where it cannot follow
the address, in no known base, which its alias rule lets reach any slot, so whether a later instruction may read a
slot is a fact of the slot and of those unresolved reads, and a read through any pointer value formed from no slot
is none of it. a slot is live where some path reads it before a marker of its own storage (`slot.begin` or
`slot.end`), the entry to a loop proved to overwrite it (`mirl.pass.analysis.overwrite`), or the function's end.
a plain store, fill or copy into a slot not live just after it goes. an ordinary write does not stop liveness, since
it may leave some bytes untouched. an ordered access may read anything, so it reads every slot. a read through no
address never reaches such a slot, and a call that is handed its address makes it escape, so neither keeps a write.

a copy whose source may fault always reads it. where its destination is dead and wholly inside a private slot, the
in-place plan of `mirl.legal.bulk` can leave just the reads at the copy, covering every source byte. a copy that
needs a loop or call stays. where the whole source is proved safe, its read depends on the destination being live.
what is live is the least set those rules give: each act on a slot some removable write writes is noted in its
block, and from each read that is no such copy the slot is followed up its block and into the predecessors, to a
marker, a proved overwrite or where it was found live already. a copy into it met on the way is a read of what it
copies, which is followed up from there in turn. so a chain of copies nothing reads goes whole, across any blocks,
and so do slots only copied into each other around a loop.

the rule by which a write is left alone: it is volatile, ordered or kept (a kept write is a fixed fact no pass
removes), it is a copy whose required reads cannot be left in place, it is overwritten only in part, past `TRACKED`
bytes, or by a write whose place only may be its own, a read that may reach its bytes comes first, or its block ends
in anything but a return while the store is listed, since a later block may read it. a write that is no plain store,
fill or copy, as a call, ends nothing.

it costs, per block, its instructions times the listed stores each may alias (`mirl.opt.held`), and across blocks
two walks of the body to number the slots and note what is done to them, a walk of the counted loops for overwrites,
then one step for each act and each predecessor of each block a slot is live into. it reads inductions and the memory
analysis (and through it ranges, loops and slots). it removes stores, which changes when a function's memory traffic
happens, so it breaks constant time and every function that requires it is skipped.

Source: [`src/opt/dse.mach`](../../../src/opt/dse.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DSE` | `Pass` | `Pass{...}` | the pass: it removes stores in place and changes no edge |

