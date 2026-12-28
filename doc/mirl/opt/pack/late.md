[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **late**

# mirl.opt.pack.late

the instructions between a group's roots that go past the last of them (doc/analysis/pack.md)

Source: [`src/opt/pack/late.mach`](../../../../src/opt/pack/late.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`mark`](#mark) | mark what goes past the last root of a group whose lanes are read: each instruction between the first root and the last that reads a root's value or a marked one's, and each that must stay behind a marked one, since the two touch one byte or neither may be passed over by the other (`quiet`) |
| [`pass`](#pass) | move the marked instructions just past the last root, in their order, the ranks from the first root on given anew to the instructions that held them |

---

## Functions

### mark

```mach
pub fun mark(w: *Work, first: Instruction, last: Instruction, late: *std.collections.vector.Vector[Instruction]) res[bool, mirl.pass.refusal.Error]
```

mark what goes past the last root of a group whose lanes are read: each instruction between the first root and the
last that reads a root's value or a marked one's, and each that must stay behind a marked one, since the two touch one
byte or neither may be passed over by the other (`quiet`)

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the group's roots |
| `first` | the root that stands first in the block |
| `last` | the root that stands last |
| `late` | the marked instructions, in the block's order |
| **returns** | whether the last can stand for all, false where a root must go past another or an instruction may not move, or why the memory analysis refused |

### pass

```mach
pub fun pass(w: *Work, first: Instruction, last: Instruction, late: *std.collections.vector.Vector[Instruction]) err[mirl.pass.refusal.Error]
```

move the marked instructions just past the last root, in their order, the ranks from the first root on given anew to
the instructions that held them

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `first` | the root that stands first in the block |
| `last` | the root that stands last |
| `late` | what `mark` gave |
| **returns** | ok, or why an edit was refused |

