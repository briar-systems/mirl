[mirl](../README.md) / [legal](README.md) / **pool**

# mirl.legal.pool

constants a target loads from read-only data in place of making them

a held format whose row states its constants `loaded` has no rule that
builds one in a register, as binary64 has none on a 32 bit RISC-V, and a
vector constant is loaded where the unit that holds it states its constants
`loaded`, as every register target's units do, or states them `zeroed` and
some bit of it is not zero, since such a unit's zero is made by the
selection table's constant rules, as neon's movi and rvv's vmv.v.i make it,
and is no load for the constant hoisting to carry. a unit that states them
`made`, as spir-v's, whose OpConstantComposite is a value of its own, or
wasm's, whose v128.const holds the bytes in the code, has none of its
vector constants loaded. a vector's lanes are integers of a byte or more, or floats, each a constant
of bits or zero: a vector of conditions has no layout in memory its
register form keeps, and an address in a lane has no bits to name it by.
every use of such a constant, as an operand or an edge's argument, reads it
instead from a global of the module: local, constant and initialised with
the constant, one per type and bit pattern, named by mirl's prefix, the
type and the bits, so every function of the module reads the same one. the
load goes just ahead of the instruction that uses it, which an edge's
argument is too, one per global the instruction's operands read, so every
operand constant of one type and bits is one value, and is reached through the
global's address constant, so
the target's addressing selects it and the target's placement puts the
global in read-only data.

the pass also makes the global of every datum a rule of the build's selection
table reads from read-only data, which no ir value holds, as the mask x86's
andpd clears a float's sign with (`mirl.machine.select.datum`): one for every
rule whose root's opcode some instruction of a function has, whose root's
type tests that instruction passes and, for a rule of one node, whose hook
holds of it, so the engine, which adds nothing to the module, finds each one
it may read. a datum formed from the rule's root (`rule.Ref.formed`) is
made for every such instruction, laid out from it. a build of a family that selects by
no table (`Build.table`), as spir-v's and wasm's, has no data.

the load reads no value of the program and the constant is public, so the
pass keeps constant time.

Source: [`src/legal/pool.mach`](../../../src/legal/pool.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `POOL` | `Lowering` | `Lowering{...}` | the pass: it adds loads in front of the instructions that use the constants and never touches an edge or a block |
| `POOLED` | `Linkage` | `Linkage{...}` | a pooled constant is seen by its module alone |

