[mirl](../README.md) / [ir](README.md) / **stamp**

# mirl.ir.stamp

the revision an analysis answers for, which every read of it checks where the cache checks its reads

a reader that edits a body reads each analysis again from the cache before it reads it on, so no reader holds a
view of an analysis across an edit. a stamp names its function by index into the module's list, which moves as
functions are added, so it never points into storage a later edit gives back. doc/analysis/journal.md states the
contract.

Source: [`src/ir/stamp.mach`](../../../src/ir/stamp.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Stamp`](#stamp) | `rec` | the revision an analysis answers for |

| Functions | |
| :--- | :--- |
| [`vouch`](#vouch) | trap where an analysis is read once its body moved past the revision it answers for |

---

## Types

### Stamp

```mach
pub rec Stamp {
    functions: *std.collections.vector.Vector[Node];
    f:         u32;
    at:        u64;
}
```

the revision an analysis answers for

| Field | Type | |
| :--- | :--- | :--- |
| `functions` | `*std.collections.vector.Vector[Node]` | the module's functions, nil where its reads are not checked |
| `f` | `u32` | the function it describes |
| `at` | `u64` | the revision of that function's body it answers for |

## Functions

### vouch

```mach
pub fun vouch(s: *Stamp)
```

trap where an analysis is read once its body moved past the revision it answers for

