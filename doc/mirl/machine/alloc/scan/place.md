[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **place**

# mirl.machine.alloc.scan.place

the walk: every bundle in start order given a location, its pin, a preferred one, a free one or one taken by
eviction, or else split (doc/machine/scan.md)

Source: [`src/machine/alloc/scan/place.mach`](../../../../../src/machine/alloc/scan/place.mach)

| Functions | |
| :--- | :--- |
| [`spill_members`](#spill_members) | carry every member of bundle `b` that is not a half's own value in pieces, false when there is none, refused when one covers several registers |
| [`walk`](#walk) | place every bundle in start order, each at its pin, a location it prefers, a free one or one taken by eviction, or else split or spilled |

---

## Functions

### spill_members

```mach
pub fun spill_members(s: *Scan, b: u32) res[bool, Error]
```

carry every member of bundle `b` that is not a half's own value in pieces, false when there is none, refused when one
covers several registers. a bundle with a member the round gave a half of its own is left to the next round, whose
form changes it, and a trial's value's split is dead

### walk

```mach
pub fun walk(s: *Scan) err[Error]
```

place every bundle in start order, each at its pin, a location it prefers, a free one or one taken by eviction, or
else split or spilled

| Parameter | |
| :--- | :--- |
| `s` | the scan, its bundles formed and described |
| **returns** | ok, or why the round was refused |

