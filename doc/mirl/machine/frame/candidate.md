[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **candidate**

# mirl.machine.frame.candidate

the locations a stage may take for its own once the frame is laid out

a location the allocator was allowed to assign is a candidate where a call leaves none of it or the frame saves it, so
writing it breaks nothing the caller keeps. whether one is free at an instruction is liveness's to say. the frame
counts its emergency slots against the candidates copy lowering and the configuration then take from, so all three
read this one list.

Source: [`src/machine/frame/candidate.mach`](../../../../src/machine/frame/candidate.mach)

Uses types from [`mirl.machine.alloc.location`](../alloc/location.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the candidates were not listed |

| Functions | |
| :--- | :--- |
| [`list`](#list) | list the candidates of a framed function |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    unlocated: mirl.machine.alloc.location.Unlocated;
}
```

why the candidates were not listed

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register the locations do not hold |

## Functions

### list

```mach
pub fun list(at: *Locations, clobbered: *Lost, saves: Slice[Save], allowed: Slice[Physical], out: *std.collections.vector.Vector[u32]) err[Error]
```

list the candidates of a framed function

| Parameter | |
| :--- | :--- |
| `at` | the locations of the target |
| `clobbered` | what a call leaves undefined. a register it keeps the low bits of is the caller's in those |
| `saves` | the registers the frame saves |
| `allowed` | the locations the allocator was allowed to assign |
| `out` | where their numbers go, ascending |
| **returns** | ok, or why they were not listed |

