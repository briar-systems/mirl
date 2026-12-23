[mirl](../README.md) / [machine](README.md) / **lowpart**

# mirl.machine.lowpart

the folding of the low half of a symbol's address into the accesses at it

this runs on a selected function after its constants are shared and before allocation. a set whose addresses are
formed in two halves names them as data (`isa.LowPart`): the row of the high half, the row that adds the low half,
and the rows of one access that take the low half as their offset. where every read of a sum is the address of such
an access, each at one offset, each access reads the high half and takes the low half itself, and the add is gone.
the offset joins the symbol's addend in both halves, so it is folded only where the high half has no other reader
or the offset is 0. the kinds matched are those of a symbol the module reaches directly, so an address read from
the global offset table and a thread-local one are left as they are.

the offset of a scaled access holds no low bits, so the address, the addend and offset with it, must be a multiple
of its scale: the global's alignment (`memory.global_align`) and the sum both are, or the add stays.

a low half named as the label of its high half, as risc-v's is, stays in the block of that label, which a copy of
the block renames with it. selection labels each such high half, so constant sharing leaves it where it is, and this
shares it: one high half stands for every other of its block that names the same place, up to a transfer of
control, across which a second one costs less than keeping the first.

nothing here names a row or an architecture. a function that requires constant time folds as any other, since an
address is public and the access it makes is the one it made.

Source: [`src/machine/lowpart.mach`](../../../src/machine/lowpart.mach)

| Functions | |
| :--- | :--- |
| [`fold`](#fold) | fold the low half of each address of a global into the accesses at it, where the set states how |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LOWPART` | `Pass` | `Pass{...}` | the step's record, by which a build turns it on or off |

## Functions

### fold

```mach
pub fun fold(a: *std.allocator.Allocator, m: *Module, f: *Function, parts: LowParts, l: *Layout) err[std.allocator.Error]
```

fold the low half of each address of a global into the accesses at it, where the set states how

| Parameter | |
| :--- | :--- |
| `a` | the allocator the pass's storage is taken from |
| `m` | the module the function is selected from |
| `f` | the function, selected and not yet allocated |
| `parts` | the target's low parts |
| `l` | the module's data layout |
| **returns** | ok, or the allocator's refusal |

