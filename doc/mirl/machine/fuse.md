[mirl](../README.md) / [machine](README.md) / **fuse**

# mirl.machine.fuse

the fusing of two adjacent instructions into one once registers are allocated

three rewritings of two instructions, the last two of them next to each
other in a block, as the set's rows state them (`isa.Testing`, `isa.Joining`,
`isa.Clearing`):

a test of a register against itself after a row of an operation a testing
names, of any form, whose result is that register, at the width the
testing's test reads, is dropped. the operation is the nearest instruction
before the test that writes a location the test reads or writes, in its
block or, from the block's start, in the one block before it, read back
from the last instruction there that branches to the block, as a rotated
loop's condition block starting with the test of what the body's last
operation wrote. the testing states the flags the operation leaves as the
test would, and
the test goes only where every other flag it leaves defined is dead after
it, and where masc's footprint of the row leaves each of those it states
defined, so a flag the test would set and the row sets otherwise, as the
carry x86's add sets and test clears, is read by nothing before it is
written again.

a copy of one register into another and the row after it that reads and
writes the copy's destination, a joining naming both rows, become the
joining's row of the destination and an address of the copy's source plus
the other operand of the second row, a register or the immediate, negated
where the joining says, in the class the joining names for addresses. the
precondition: the second row's destination is the copy's, its other operand
is not the copy's destination nor a register sharing its number, as the
copy wrote it, and an immediate negated still fits, and every location the
two rows and the joined row leave unlike each other is dead after the
second (`mirl.machine.dead`), as the flags x86's add writes and lea does
not. the joining states that the joined row leaves the destination as the
two do. the same two the other way round, the row of a register and then a
copy of that register into another, become the joining's row of the copy's
destination, at the row's width, and an address of the row's register plus
its other operand, as x86's `add edi, 1` and `mov rax, rdi` as
`lea eax, [rdi + 1]`, where the row's register, which the joined row leaves
as it was, is dead after the copy with the rest the two and the joined row
leave unlike. the copy is at least as wide as the row, so it carries what
the row wrote and the joined row writes the same.

a whole write of a register and the row after it that merges into the
register, a clearing naming both rows, become the clearing's row of that
register at both operands and the merge. the precondition: the merge's
operand 0 names the register the write wrote, no other operand of it names
a register sharing storage with that one, so the merge reads the register
only where it keeps bits, and every location the write and the clearing
row leave unlike each other is dead after the merge, which the scan from
the write asks of the merge too. the clearing states that the two leave
the register itself unlike only in bits the merge writes, so it holds the
same after the merge either way.

the compilation hands no joinings for a function that requires constant
time, whose walk refuses an address formed from a secret, as lea's, where
it takes the add the joining replaces. its walk reads a register xored with
itself as public zero, as the write a clearing replaces is public where its
source is, so clearings stand there too.

an instruction that writes only registers and flags, transfers no control, is
not volatile and reads none of what it writes, as x86's cmp, a load or the
making of an address, is dropped where the same row of the same operands and
state stands before it, in its block or, from the block's start, in the one
block before it, read back from the last instruction that branches to the
block, with nothing between writing a location either reads or writes. where
it reads memory, as `cmp rdx, [rdi]`, nothing between may write any, order the
accesses around it or be volatile, as no address is compared here
(`dead.disturbs`), but for memory the program never writes, as a constant of
read-only data its operands name by symbol (`formed.reads_named_cells`). a
call or a trap between stops the walk, since its row does not state what the
convention clobbers. its registers and flags then hold what it would write, so
no location changes, as `if (d < k)` and `if (d == k)` on one pair leave one
cmp on either side of the branch, and a vector constant read twice is loaded
once where its register still holds it. selection makes such a constant at each
of its reads, and only once registers are assigned is it known which are left
alone between two, so none is ever stored to the stack for being kept. the
instructions a function holds more than once are found through a table of them
(`twins`), and no other is asked of.

tests go first, so a test that would keep an add's flags live is gone
before the add is asked of. dropping either instruction writes less, and a
write is dropped only where what it wrote is dead, so no rewriting makes a
location live that an earlier one, of this stage or the zeroing stage,
found dead. a clearing writes what the write did and drops a read, so it
changes no verdict. this runs after the zeroing stage and before layout, where
every location is assigned. a value binding record before a dropped
instruction stands before the one now in its place, one between the two
instructions of a pair or right after them reads its value where the one row
leaves it, and any other that read what the pair wrote and the row does not
reads nothing.

nothing here names a set: the rows are the set's, read as data.

Source: [`src/machine/fuse.mach`](../../../src/machine/fuse.mach)

| Functions | |
| :--- | :--- |
| [`register_of`](#register_of) | the register operand `o` names whole, a tie of one register to itself included, NO_REGISTER for any other |
| [`fuse`](#fuse) | fuse the adjacent instructions of function `f` the set's testings, joinings and clearings name, where nothing live is left unlike them |
| [`joins`](#joins) | whether some joining of `js` has instruction `tied`'s row as its second row, so a copy beside it into or out of what it writes is joined with it once they share no register, and costs nothing either way (`mirl.machine.alloc`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FUSE` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |

## Functions

### register_of

```mach
pub fun register_of(o: Operand) masc.core.register.Id
```

the register operand `o` names whole, a tie of one register to itself included, NO_REGISTER for any other

### fuse

```mach
pub fun fuse(a: *std.allocator.Allocator, m: *Module, f: *Function, ctx: *masc.core.state.Context, ts: Testings, js: Joinings, cs: Clearings) err[std.allocator.Error]
```

fuse the adjacent instructions of function `f` the set's testings, joinings and clearings name, where nothing live
is left unlike them

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rewriting takes and gives back |
| `m` | the module `f` is of, which states what its globals are |
| `f` | the allocated, framed function, its copies lowered and loops expanded, not yet laid out |
| `ctx` | the context masc's footprints are asked under |
| `ts` | the set's testings |
| `js` | the set's joinings |
| `cs` | the set's clearings |
| **returns** | ok, or the allocator's refusal, the function then holding the instructions fused so far |

### joins

```mach
pub fun joins(js: Joinings, tied: *InstructionData) bool
```

whether some joining of `js` has instruction `tied`'s row as its second row, so a copy beside it into or out of
what it writes is joined with it once they share no register, and costs nothing either way (`mirl.machine.alloc`)

