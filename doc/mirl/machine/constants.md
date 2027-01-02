[mirl](../README.md) / [machine](README.md) / **constants**

# mirl.machine.constants

the sharing of the constants a selected function forms more than once, and their hoisting out of loops

selection forms a constant its rule cannot take as an immediate at each instruction that reads it, as a 64-bit
immediate x86-64 forms by movabs, a symbol's address a load from the global offset table forms, or a word aarch64
forms by movz. two instructions that form the same value (`mirl.machine.formed`), each the one write of its virtual
register, where the first dominates the second, leave the second's register needless: the second is dropped and
every operand naming its register names the first's. the blocks are walked down the dominator tree, so the
instruction that stays dominates every one it stands for, and the instructions forming a constant are found through
a table keyed by what they form, scoped to the tree, never by comparing pairs. a value built from constants, one
such instruction that reads registers holding values built so (`formed.built`), is shared alike, its reads named by
the registers standing for them as the walk reaches it, so two that read one value build one. a constant made by
several instructions that write one register one after the other, as risc-v's auipc and addi form an address, is
shared as one (`run`), and where the first carries a label the last names, the label stands for the dropped one's too.

a value built inside a loop is then moved to the end of the block that immediately dominates the header of the
outermost loop holding it, ahead of what leaves that block, where every register it reads is written by then, so it
is built once before the loop and not on every trip. it reads only constants, so it may run where the loop is not
entered. one made by several instructions stays (`movable`).

this runs before allocation, so the one register is a value the allocator carries like any other, and where it has
no room for it the allocator forms it again by its instruction at each run of its reads instead of storing it
(`mirl.machine.alloc.remade`): a constant is formed once and kept, and formed again only under register pressure.
a constant is public, so no secret is held longer, and the walk of constant-time code reads the one register as it
read each.

Source: [`src/machine/constants.mach`](../../../src/machine/constants.mach)

| Functions | |
| :--- | :--- |
| [`share`](#share) | share the constants function `f` forms more than once |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CONSTANTS` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |

## Functions

### share

```mach
pub fun share(a: *std.allocator.Allocator, m: *Module, f: *Function, sh: *Shape) err[std.allocator.Error]
```

share the constants function `f` forms more than once

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk's storage is taken from |
| `m` | the module the function is selected from |
| `f` | the function, selected and not yet allocated |
| `sh` | its shape, whose blocks and edges sharing keeps |
| **returns** | ok, or the allocator's refusal |

