[mirl](../README.md) / [opt](README.md) / **sink**

# mirl.opt.sink

address sinking: a constant step of an address that a load or store in another block reads is formed again in that
block, so selection names it in the access's memory operand

selection covers the instructions of one block at a time (`mirl.machine.select.engine`), so a `ptr.add` of a
constant becomes part of an access's memory operand only where it stands in the access's block. common
subexpression elimination and loop invariant code motion merge and move such steps across blocks, as they should
for what costs an instruction, and a step of one block that an access of another reads is then formed in a register
and held from its block to the access: across a call, in a register the callee saves, which pushes another value
into the frame. the step costs nothing where the access names it, so this pass makes a copy of it ahead of the first
access of each other block that reads it, and those accesses read the copy. the step's own block keeps it for its
own reads, and a step nothing reads after is erased.

an access is one whose address operand is the step's result and no other operand is, and whose address the family
names in the access's memory operand as a displacement of the step's constant from a register (`mirl.target.folding`),
asked of the family's own description of its addresses, so a constant no displacement holds keeps the register. the
base the step reads dominates the step, which dominates the access, so the copy reads a value every path to it
defined. a step from a slot's address is left alone: the allocator makes a frame address again at each read
(`mirl.machine.alloc.remade`) and the frame walk follows it (`mirl.machine.addressed`).

it runs after the family's last common subexpression elimination, which would merge the copies back, and adds no
block, edge or frame access. it changes which registers the code holds, so every function that requires constant
time is skipped.

Source: [`src/opt/sink.mach`](../../../src/opt/sink.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SINK` | `Pass` | `Pass{...}` | the pass: it copies steps into the blocks of their accesses and erases the ones left unread, never an edge |

