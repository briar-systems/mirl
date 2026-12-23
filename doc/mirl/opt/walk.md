[mirl](../README.md) / [opt](README.md) / **walk**

# mirl.opt.walk

pointer walking: accesses whose addresses a target cannot name in their memory operands read them from a pointer the
loop steps instead

an access of an array at a loop's index is an address plus the index times the element's bytes plus a constant
(`mirl.pass.analysis.memory`). where the family names that whole in the access's memory operand
(`mirl.target.folding`) it costs no instruction. where it does not, as on a target with no scaled index, or one whose
scaled index takes no displacement and the constant steps unrolling leaves are such, each access forms its address on
every trip. this pass gives the loop's header a pointer that holds the address of the first of them and steps by the
bytes the index moves by (`mirl.transform.stepping`), and each access reads the pointer plus its constant from it,
which every memory operand has room for.

the index is a stepping parameter of the loop's header (`mirl.pass.analysis.induction`) as wide as the address, public
with every start, whose next value may reach the header through the blocks of one edge rotation leaves. an access is a
load or a store of a block no loop inside holds, of one place whose offset's value is the index and whose address
starts from a public value defined outside the loop that is no slot's address, since promotion takes a slot out of
memory by its own steps alone. the accesses from one start at one multiple of the index share a pointer where the
constants between them are displacements the family names. every sum wraps at the address's width, as the addresses
read before did, so each access reads the address it read.

the pointers cost the loop an instruction and a register each, and take the place of what forms the addresses on each
trip: a multiple of the index for each constant under it, and a sum with each start where no operand takes the index.
they are made where they are fewer, or as few where one serves accesses of several constants, which a target may then
pair, and at most `POINTERS` for one index. the arithmetic nothing reads after is left to dead code removal.

it runs after rotation and the rows it is followed by, the last that move accesses by what they may touch, as a
pointer the loop steps tells the memory analysis less than the address it stands for. it costs each stepping
parameter one walk of its loop's own blocks and the effect of each load and store there. it changes the instructions
a trip runs, so it breaks constant time and every function that requires it is skipped.

Source: [`src/opt/walk.mach`](../../../src/opt/walk.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WALK` | `Pass` | `Pass{...}` | the pass: it adds header parameters and edge arguments and moves no edge |

