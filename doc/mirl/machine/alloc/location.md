[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **location**

# mirl.machine.alloc.location

the locations an allocator assigns, numbered once per target, and the
storage they share

a location is a register row of the target's register file or a cell of a
memory-backed class the target supplies. register rows come first, numbered
as the file orders them, then the cells of each memory class, the classes in
the order the target supplies them. one register equals no unit of storage here:
two rows share storage when the storage model says they do, masc's overlap
of the bank, offset, stride, piece count and width of each row at every
multiplier of its scale, so a sub-register shares with the registers it is part of, a
pair with each of its halves and a scalable register with the fixed width
registers it holds. a cell shares with nothing but itself, since a memory
class states no layout against another. the numbering reads no address, so
it is the same on every run.

a value whose group covers several registers, as a risc-v vector group under
m2, is at the location of the group's tuple, which shares storage with each
of its members. a list's value is at the location of its first register and
covers the registers of its class numbered after it, as a list of two from
register 8 covers register 9. a cell is never part of a group or a list.

Source: [`src/machine/alloc/location.mach`](../../../../src/machine/alloc/location.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the locations of a target were not numbered |
| [`Unlocated`](#unlocated) | `tag` | why a location was not found |
| [`Placed`](#placed) | `rec` | a memory class and its place in the order the target supplies them |
| [`Locations`](#locations) | `rec` | the locations of a target |

| Functions | |
| :--- | :--- |
| [`init`](#init) | the locations of a target |
| [`dnit`](#dnit) | give back the locations' storage |
| [`count`](#count) | how many locations there are |
| [`place_of`](#place_of) | the place of a memory class in the order the target supplies them, none when it supplies no such class |
| [`locate`](#locate) | the number of a location, a memory cell found in O(log n) of the classes |
| [`physical`](#physical) | the location a number names, which must be below count |
| [`keys`](#keys) | how many classes the locations are members of: the register file's class rows, then the memory classes in the order the target supplies them, each numbered by that place as its key |
| [`key`](#key) | the key of a class, none when it is not a class of these locations |
| [`key_at`](#key_at) | the key of the class a location, which must be below count, is a member of |
| [`past`](#past) | the location `k` registers of its class past location `at`, which must be below count: the register numbered k after it, NONE when its class has none there or `at` is a cell and k is not 0 |
| [`before`](#before) | the location `k` registers of its class before location `at`, which must be below count, NONE when its class has none there or `at` is a cell and k is not 0 |
| [`shares`](#shares) | the locations sharing storage with a location, itself first |
| [`members`](#members) | the rows a location's value is made of where the location is a tuple, which holds no storage of its own, none for any other location |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no location |

## Types

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    size;
    duplicate: u32;
}
```

why the locations of a target were not numbered

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `size` |  | the locations do not fit the numbering |
| `duplicate` | `u32` | the place of a memory class the target supplies again |

### Unlocated

```mach
pub tag Unlocated: u8 {
    unfiled:  masc.core.register.Id;
    register: masc.core.register.Id;
    cell:     Cell;
}
```

why a location was not found

| Case | Payload | |
| :--- | :--- | :--- |
| `unfiled` | `masc.core.register.Id` | the register, asked of locations with no register file |
| `register` | `masc.core.register.Id` | the register, which the register file does not have |
| `cell` | `Cell` | the cell, of a class the target does not supply or past its count |

### Placed

```mach
pub rec Placed {
    class: *Memory;
    place: u32;
}
```

a memory class and its place in the order the target supplies them

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `*Memory` | the class |
| `place` | `u32` | its place in that order |

### Locations

```mach
pub rec Locations {
    file:     *masc.core.register.File;
    memories: std.collections.vector.Vector[*Memory];
    bases:    std.collections.vector.Vector[u32];
    placed:   std.collections.vector.Vector[Placed];
    shares:   Lists[u32];
    count:    u32;
}
```

the locations of a target

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `*masc.core.register.File` | the register file, nil for a set with none |
| `memories` | `std.collections.vector.Vector[*Memory]` | the memory-backed classes, in the order the target supplies them |
| `bases` | `std.collections.vector.Vector[u32]` | the first location of each memory class's cells, in that order |
| `placed` | `std.collections.vector.Vector[Placed]` | each memory class and its place, sorted by address to find a class's place and never to number anything |
| `shares` | `Lists[u32]` | each location's locations sharing storage with it, itself first |
| `count` | `u32` | how many locations there are |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, file: *masc.core.register.File, memories: Slice[*Memory]) res[Locations, Error]
```

the locations of a target

| Parameter | |
| :--- | :--- |
| `a` | the allocator the locations take |
| `file` | the target's register file, nil for a set with none |
| `memories` | the memory-backed classes the target supplies |
| **returns** | the locations, or why they were not numbered |

### dnit

```mach
pub fun dnit(l: *Locations) err[std.allocator.Error]
```

give back the locations' storage

### count

```mach
pub fun count(l: *Locations) u32
```

how many locations there are

### place_of

```mach
pub fun place_of(l: *Locations, c: *Memory) opt[u32]
```

the place of a memory class in the order the target supplies them, none
when it supplies no such class

### locate

```mach
pub fun locate(l: *Locations, p: Physical) res[u32, Unlocated]
```

the number of a location, a memory cell found in O(log n) of the classes

| Parameter | |
| :--- | :--- |
| **returns** | the number, or the location refused as a register of locations with no register file, a register the file does not have, or a cell the target does not supply |

### physical

```mach
pub fun physical(l: *Locations, at: u32) Physical
```

the location a number names, which must be below count

### keys

```mach
pub fun keys(l: *Locations) u32
```

how many classes the locations are members of: the register file's class
rows, then the memory classes in the order the target supplies them, each
numbered by that place as its key

### key

```mach
pub fun key(l: *Locations, c: Class) opt[u32]
```

the key of a class, none when it is not a class of these locations

### key_at

```mach
pub fun key_at(l: *Locations, at: u32) u32
```

the key of the class a location, which must be below count, is a member of

### past

```mach
pub fun past(l: *Locations, at: u32, k: u32) u32
```

the location `k` registers of its class past location `at`, which must be
below count: the register numbered k after it, NONE when its class has none
there or `at` is a cell and k is not 0

### before

```mach
pub fun before(l: *Locations, at: u32, k: u32) u32
```

the location `k` registers of its class before location `at`, which must be
below count, NONE when its class has none there or `at` is a cell and k is not 0

### shares

```mach
pub fun shares(l: *Locations, at: u32) Slice[u32]
```

the locations sharing storage with a location, itself first

### members

```mach
pub fun members(l: *Locations, at: u32) masc.core.register.Rows
```

the rows a location's value is made of where the location is a tuple, which holds no storage of its own, none for
any other location

