[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **sets**

# mirl.machine.alloc.scan.sets

the active and inactive sets of the walk: per location, the bundles placed there that are live at the current
position and those in a hole, and the heaps that move a bundle between them as the position passes

Source: [`src/machine/alloc/scan/sets.mach`](../../../../../src/machine/alloc/scan/sets.mach)

| Functions | |
| :--- | :--- |
| [`unlink`](#unlink) | take a bundle off its location's list |
| [`activate`](#activate) | make a bundle active at its location, counted busy in every location sharing its storage and keyed by the end of its current segment |
| [`deactivate`](#deactivate) | take an active bundle off its location's active list, no longer counted busy in the locations sharing its storage |
| [`advance`](#advance) | move the sets to a position: an active bundle whose segment ended waits in a hole or is done, and an inactive one whose next segment began is active again |
| [`reaching`](#reaching) | the first bundle on a location's list from a given one on whose group covers the location a number of registers past the one it is listed at |

---

## Functions

### unlink

```mach
pub fun unlink(s: *Scan, heads: *std.collections.vector.Vector[u32], b: u32, at: u32)
```

take a bundle off its location's list

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `heads` | the lists, the active or the inactive |
| `b` | the bundle |
| `at` | its location |

### activate

```mach
pub fun activate(s: *Scan, b: u32) err[Error]
```

make a bundle active at its location, counted busy in every location sharing its storage and keyed by the end of
its current segment

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle, its location and cursor set |
| **returns** | ok, or the allocator's refusal |

### deactivate

```mach
pub fun deactivate(s: *Scan, b: u32)
```

take an active bundle off its location's active list, no longer counted busy in the locations sharing its storage

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |

### advance

```mach
pub fun advance(s: *Scan, p: u32) err[Error]
```

move the sets to a position: an active bundle whose segment ended waits in a hole or is done, and an inactive one
whose next segment began is active again

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `p` | the position, never behind the last one |
| **returns** | ok, or the allocator's refusal |

### reaching

```mach
pub fun reaching(s: *Scan, w: u32, j: u32) u32
```

the first bundle on a location's list from a given one on whose group covers the location a number of registers
past the one it is listed at

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `w` | the bundle the search starts at, NONE for the end of the list |
| `j` | how many registers past its location |
| **returns** | the bundle, NONE when none does |

