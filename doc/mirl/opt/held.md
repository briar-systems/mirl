[mirl](../README.md) / [opt](README.md) / **held**

# mirl.opt.held

the accesses a pass holds as it walks, indexed by the base and offset of the place of each, so an access asks only
those it may alias

a set holds places, each with what the pass keeps about it. `same` answers the accesses of one base, which alone may
be exactly a place or lie in it (`memory.alias`'s must, `memory.lies_in`), and `near` those any base may alias a
place through. both answer every access the memory analysis does not prove apart, and may answer more, so the pass
asks the analysis of each one it is given.

the accesses of one base stand in chains. one at a constant offset (`memory.at_offset`) of at most `GRAIN` bytes is
chained by the run of `GRAIN` offsets its first byte lies in, so a question at a constant offset reads the runs a
byte of it can share and no others. every other one is in the base's loose chain, which every question of the base
reads.

Source: [`src/opt/held.mach`](../../../src/opt/held.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Entry`](#entry) | `rec` | one held access |
| [`Set`](#set) | `rec` | the held accesses |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty set |
| [`dnit`](#dnit) | give back a set's storage |
| [`clear`](#clear) | hold nothing, in time proportional to what was held |
| [`live`](#live) | whether entry `id` is held |
| [`entry`](#entry-1) | entry `id`, until the next `add` or `clear` |
| [`add`](#add) | hold an access, answering its entry |
| [`remove`](#remove) | hold entry `id` no longer |
| [`same`](#same) | the entries of the place's own base that may share a byte with it, into `out`, emptied first, in the order they were added |
| [`near`](#near) | the entries that may alias a place, into `out`, emptied first: those of its own base that may share a byte with it, and every entry of each other base it may alias |
| [`shared`](#shared) | the entries of every base but a private slot or a pointer into one, which an access through no address may reach, into `out`, emptied first |
| [`all`](#all) | every entry, into `out`, emptied first |

---

## Types

### Entry

```mach
pub rec Entry[T] {
    place:  Place;
    item:   T;
    live:   bool;
    bucket: u32;
    at:     u32;
    chain:  u64;
    loose:  bool;
    prev:   u32;
    next:   u32;
}
```

one held access

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `Place` | where it accesses |
| `item` | `T` | what the pass keeps of it |
| `live` | `bool` | it is held |
| `bucket` | `u32` | its base's bucket |
| `at` | `u32` | its position among the bucket's entries |
| `chain` | `u64` | the key of the offset chain it is in, meaning nothing where `loose` |
| `loose` | `bool` | it is in the bucket's loose chain |
| `prev` | `u32` | the entry before it in its chain, NONE for the first |
| `next` | `u32` | the entry after it, NONE for the last |

### Set

```mach
pub rec Set[T] {
    entries: std.collections.vector.Vector[Entry[T]];
    buckets: std.collections.vector.Vector[Bucket];
    based:   std.collections.map.Map[u64, u32];
    chains:  std.collections.map.Map[u64, u32];
    used:    [memory.CLASSES]std.collections.vector.Vector[u32];
}
```

the held accesses. an entry's id is never taken again before `clear`, so ids order the entries as they were added

| Field | Type | |
| :--- | :--- | :--- |
| `entries` | `std.collections.vector.Vector[Entry[T]]` | every entry added since the last `clear`, the dead among them |
| `buckets` | `std.collections.vector.Vector[Bucket]` | a bucket per base ever held |
| `based` | `std.collections.map.Map[u64, u32]` | a base's bucket by its key |
| `chains` | `std.collections.map.Map[u64, u32]` | the first entry of an offset chain by its key |
| `used` | `[memory.CLASSES]std.collections.vector.Vector[u32]` | by kind, the buckets that hold an entry |

## Functions

### init

```mach
pub fun init[T](a: *std.allocator.Allocator) Set[T]
```

an empty set

### dnit

```mach
pub fun dnit[T](s: *Set[T]) err[std.allocator.Error]
```

give back a set's storage

### clear

```mach
pub fun clear[T](s: *Set[T])
```

hold nothing, in time proportional to what was held

### live

```mach
pub fun live[T](s: *Set[T], id: u32) bool
```

whether entry `id` is held

### entry

```mach
pub fun entry[T](s: *Set[T], id: u32) *Entry[T]
```

entry `id`, until the next `add` or `clear`

### add

```mach
pub fun add[T](s: *Set[T], place: Place, item: T) res[u32, std.allocator.Error]
```

hold an access, answering its entry

| Parameter | |
| :--- | :--- |
| `s` | the set |
| `place` | where it accesses |
| `item` | what the pass keeps of it |
| **returns** | the entry, or the allocator's refusal, after which the set is good only for `dnit` |

### remove

```mach
pub fun remove[T](s: *Set[T], id: u32)
```

hold entry `id` no longer

### same

```mach
pub fun same[T](s: *Set[T], place: Place, out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

the entries of the place's own base that may share a byte with it, into `out`, emptied first, in the order they
were added

### near

```mach
pub fun near[T](s: *Set[T], place: Place, out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

the entries that may alias a place, into `out`, emptied first: those of its own base that may share a byte with
it, and every entry of each other base it may alias

### shared

```mach
pub fun shared[T](s: *Set[T], out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

the entries of every base but a private slot or a pointer into one, which an access through no address may reach, into
`out`, emptied first

### all

```mach
pub fun all[T](s: *Set[T], out: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

every entry, into `out`, emptied first

