[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **rules**

# mirl.target.register.x86.rules

the x86-64 selection table: rules, constants and the classes that hold values

every instruction is a row of masc's catalog and every class a class of its
register file. integers, conditions and pointers live in the 64-bit general
registers and each operation names the view of the width it runs at, eax or
al or rax of one location, so a value read at several widths is never
copied between views. a value narrower than 64 bits leaves the bits above
it undefined, but a condition, which every rule keeps 0 or 1 in the whole
register, so the zero extension of a comparison's result, and of that, is
the value as it stands (mirl.machine.select.match.clean). so is the zero
extension of a value an integer load or a constant rule writes zero extended
through the whole register, every load and reload of a byte, a word or a
doubleword being movzx or a 32-bit move, and every and at 32 bits a 32-bit
or 64-bit and, a truncation to i1, which is an and with 1 at 32 bits, and an
i1 and, or or xor of such values, which run at 32 bits (`hook.extended_00`).
an i1 is 0 or 1 through the low 32 bits, so its zero extension to 32 bits or
fewer is a copy and only one to 64 bits clears the bits above. the sign extension of a 32-bit and of a
constant whose bit 31 is clear is that zero extension too
(`hook.unsigned_and_00`), and the unsigned conversion of such a value to a float converts the register as it
stands, a byte or word at 32 bits and a doubleword at 64, with no extension
of its own. the sign
extension of a load whose one use it is, with no write to memory between
them, is the load itself by movsx or movsxd from memory, at every address
form a load takes. an index that is an offset index, `i + k` at the
address's width, is `i` with `k` scaled into the displacement, at every
address form with an index, scaled or not, whatever instruction reads it,
lea and the sign extending loads among them. a load whose one use is a binary
integer, float or vector operation is that operation's memory operand, at
every address form a load takes, a legacy packed form only where the load
states 16 bytes of alignment (`hook.aligned_16`). an indexed load, store or lea of a local
takes the local's frame slot as its base (`framed`), so it is one access off
the stack or frame pointer with the slot's offset in its displacement, and
never a lea of the slot's address then the access. a product by a constant of 3, 5 or 9 is one
lea of the operand plus itself scaled by 2, 4 or 8 (`hook.times_01`), no
longer than imul and faster, and a constant added to such a product, or to
a sum of a register and another scaled by 2, 4 or 8, is the displacement of
that lea (`hook.times_11`, `hook.scaled_21`). a product by 3, 5 or 9 times 2, 4 or 8
that an add alone reads is two leas, as many instructions as imul and the add, the second scaling the first into the
other addend (`hook.shifted_times_10`). any other factor keeps imul, as more instructions cost more bytes than the
cycle they save, the low bits being the product's at any width. no rule reads the
flags imul writes and lea does not, since the flags are no class, but a
function that requires constant time keeps imul, as its walk refuses lea of a
secret where it takes imul. a byte or word
operation whose result needs no extension runs at 32 bits, whose write ends
the whole value, and every narrower write is the read and write of a tie, so
no result is ever partly written.

x86's two operand forms read and write their first operand, which a rule
states as a tie of the result to the operand it replaces, and an
instruction that merges into its destination, as cvtsi2sd, follows a whole
write of it. one whose merge reads the value it converts, as cvtss2sd,
sqrtsd or punpcklbw of a register with itself, ties its destination to that
value instead, so the allocator copies it only where the two cannot share a
register and a copy into its own register is never made. the flags are no class: a compare and the branch, set or move
that reads them are one expansion, and masc's rows state what each reads
and writes of rflags. division, the high half of a product, a variable shift
and the string moves read and write fixed registers, which the expansion
copies its operands into and its results out of. every move between two
general registers an expansion makes is a copy, which the allocator places
both ends of together where it can and copy lowering drops when it reads
the location it writes, but a 32-bit move whose write clears the bits
above, which the rule needs. a compare and exchange of
two words is lock cmpxchg16b, whose row reads rdx:rax and rcx:rbx and writes
rdx:rax implicitly, so the expected words move into rax and rdx, the desired
ones into rbx and rcx, and the words found out of rax and rdx. the wide
legalisation makes one only under cx16, which the row requires.

a cost is two for each instruction an expansion emits, with a multiply
counting three and a divide twelve. it is less by one for each instruction
the pattern covers, and by one when the rule takes a constant as an
immediate or folds an address into a memory operand.

a float constant is loaded from read-only data, which the pool legalisation
makes before selection. so is a float's sign or magnitude mask, a datum the
sign rules state (`mirl.machine.select.datum`), the memory operand of the one
packed and or xor that applies it, at every scalar and packed float type and
in the vex form a build with avx writes, so neg, abs and copysign never build
a mask in a register. a constant an expansion needs otherwise, as the bounds
of a saturating conversion, is built in a general register and moved across.

Source: [`src/target/register/x86/rules.mach`](../../../../../src/target/register/x86/rules.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TABLE` | `Table` | `Table{...}` | the selection table of x86-64 |

