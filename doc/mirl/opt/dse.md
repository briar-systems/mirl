[mirl](../README.md) / [opt](README.md) / **dse**

# mirl.opt.dse

dead store elimination: a store whose bytes a later store of its block writes again, with nothing between that may
read them, is removed, and so is one into a slot whose address never escapes that nothing reads on any path before
the slot's storage ends or the function returns

the blocks are walked one at a time in order, keeping the stores whose bytes nothing has read since: a store joins
the list, and an instruction that may read a byte a listed store wrote takes that store off it, as the memory
analysis places both (an access through no address that reads, as a call, takes off every one but those of a slot
whose address never escapes, and an ordered access takes off every one). an instruction the program may stop at
(`mirl.opt.instance.may_stop`) takes off every one but those of such a slot too, since memory then holds what was
written before it. a plain store whose place is exactly a listed store's (`must`) ends that store, which goes. a fill
of a known length joins the list as a store does, and a listed write of at most `TRACKED` bytes also goes once later
plain stores and fills have written every byte of it between them, each lying within it at a known offset
(`memory.lies_in`), as a zeroed array then stored element by element is. where the block ends in a return, every
listed store into a slot whose address never escapes goes too, since nothing can read that slot once the function has
returned.

across blocks, a slot whose address never escapes is reached only by accesses whose address is formed from it
(`mirl.pass.analysis.slots`). the memory analysis places such an access in the slot, or, where it cannot follow
the address, in no known base, which its alias rule lets reach any slot, so whether a later instruction may read a
slot is a fact of the slot and of those unresolved reads. a slot is live where some path reads it before a marker of its own storage
(`slot.begin` or `slot.end`) or the function's end: a backward problem over the blocks (`mirl.ir.cfg.flow`), whose
facts are the slots some removable store writes. a block gens a slot it may read before a marker of it, and kills
a slot it marks. an ordered access, which may read anything, gens every slot. each block is then walked from its
end, the slots live out of it in hand, and a plain store into a slot not live just after it goes: on no path does
anything read what it wrote before the slot's storage ends, the function returns, or the path never leaves a loop.
a read through no address never reaches such a slot, and a call that is handed its address makes it escape, so
neither keeps a store.

the rule by which a store is left alone: it is volatile, ordered or kept (a kept write is a fixed fact no pass
removes), it is overwritten only in part, past `TRACKED` bytes, or by a write whose place only may be its own, a read that may reach its
bytes comes first, or its block ends in anything but a return while the store is listed, since a later block may
read it. a write that is no plain store or fill, as a call, ends nothing.

it costs, per block, its instructions times the listed stores each may alias (`mirl.opt.held`), and across blocks
one walk of the body to gather what each block gens and kills, one solve of the problem, and one walk back of each
block. it reads the memory analysis (and through it ranges, loops, slots and inductions). it removes stores, which
changes when a function's memory traffic happens, so it breaks constant time and every function that requires it
is skipped.

Source: [`src/opt/dse.mach`](../../../src/opt/dse.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DSE` | `Pass` | `Pass{...}` | the pass: it removes stores in place and changes no edge |

