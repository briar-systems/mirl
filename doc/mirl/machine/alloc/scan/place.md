[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **place**

# mirl.machine.alloc.scan.place

the walk: every bundle in start order given a location, its pin, a preferred one, a free one or one taken by
eviction, or else split (doc/machine/scan.md)

Source: [`src/machine/alloc/scan/place.mach`](../../../../../src/machine/alloc/scan/place.mach)

| Functions | |
| :--- | :--- |
| [`walk`](#walk) | place every bundle in start order, each at its pin, a location it prefers, a free one or one taken by eviction, or else split or spilled |

---

## Functions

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

