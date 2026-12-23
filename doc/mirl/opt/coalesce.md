[mirl](../README.md) / [opt](README.md) / **coalesce**

# mirl.opt.coalesce

the coalescing of narrow loads: adjacent narrow loads a function joins into one integer become one load of it

a front end reads a word at a byte offset as its bytes, each loaded, widened and shifted to its place and joined by
`or`, since a wide load through a pointer of no stated alignment is a misaligned access its language refuses. this
pass makes that join one load of the integer, and a byte reversal of it where the join puts the bytes in the order
opposite the target's.

a join is an `or` of an integer of 16, 32 or 64 bits and the tree of operations beneath it: an `or` of two
subtrees, a `shl` of a subtree by a constant whole number of bytes below its width, a zero extension of a subtree of
a narrower integer, and at each leaf a plain load of an integer of whole bytes. the walk follows each subtree with
the shift it is placed at, and holds every operation's width over it, so a bit a narrower operation or a shift
drops is a leaf that does not fit, never a byte of the join. any other leaf, a sign extension, a shift by a
variable, a shift not a whole number of bytes or a leaf past `PIECES` loads is no join. the operands of an `or`
may come in any order and nest any way.

every load of a join stands in the join's block, none is volatile, kept, coherent or ordered, and the memory
analysis places each at one base and one offset form, apart only in the constant: they are the bytes of one run.
each byte of the integer is then one byte of the run, the byte that piece loads, at the place the piece's own byte
order and its shift put it: a gap, a byte twice, a byte the integer does not hold or a run longer than the
integer is no join. where each byte stands where a load of the run in the target's byte order puts it, the join is
that load, and where each stands where it puts the byte at the mirrored place, the join is that load reversed
(`bswap`), taken only where the target reverses bytes in one instruction (`Bytes.swap`), since elsewhere the
reversal costs what the join did.

the load is made at the join's root, after every load of the join, and reads exactly the bytes they read, so it
reaches no page they did not. it reads them later than the first of them, so nothing between that first load and
the root may write memory or order an access, as the memory analysis states each instruction there
(`memory.effect_of`): with no write between, it reads what they read, and where one of them would fault it faults
with memory as that one found it. it is one access where they were several, which is a misaligned one unless the run's start
is known aligned to the integer: a slot or a global the module defines whose alignment and offset form keep it
so, or the first load stating that alignment. a misaligned one is made only where the target's address model
carries out a misaligned access (`Target.misaligned`) and its hardware does so as one access, never a fault or a
trap a system's handler stands in for (`Bytes.unaligned`): x86-64 and aarch64 under a system, risc-v with
zicclsm, and webassembly, whose alignment is a hint. elsewhere the loads are left.

the load states the alignment the run is known to have, and is public where every load of the join is. the root
takes the result, and the pass erases each load, extension, shift and `or` beneath it that nothing reads any more,
since dead code removal keeps a load that may fault, and leaves each one another reader keeps. a join beneath another, as a
32-bit join widened into a 64-bit one, is made first, since its root stands first in the block, and the outer one
then reads it as a load of four bytes. it removes loads, which changes when a function's memory traffic happens,
so it breaks constant time and every function that requires it is skipped. it costs, per `or`, a walk of at most
`NODES` operations, and per join it makes, the instructions between its first load and its root.

Source: [`src/opt/coalesce.mach`](../../../src/opt/coalesce.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COALESCE` | `Pass` | `Pass{...}` | the pass: it adds a load, and a byte reversal, in front of each join it takes, and changes no edge |

