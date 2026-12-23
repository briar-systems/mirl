[mirl](../../README.md) / [machine](../README.md) / [layout](README.md) / **thread**

# mirl.machine.layout.thread

jump threading: a block that only jumps is bypassed

every name of a block that does nothing but jump to another block becomes
the name of the block the chain of such jumps ends at. the entry stays, and
so does a jump to itself, a chain that closes on itself, and a jump a
partner operand names.

Source: [`src/machine/layout/thread.mach`](../../../../src/machine/layout/thread.mach)

Uses types from [`mirl.machine.layout.exit`](exit.md).

| Type | | |
| :--- | :--- | :--- |
| [`Threads`](#threads) | `rec` | where each block's name goes |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back a threading's storage |
| [`thread`](#thread) | the block each block that only jumps lands at |
| [`resolve`](#resolve) | the block a name lands at |
| [`removed`](#removed) | whether a block is bypassed |

---

## Types

### Threads

```mach
pub rec Threads {
    land: std.collections.vector.Vector[u32];
}
```

where each block's name goes

| Field | Type | |
| :--- | :--- | :--- |
| `land` | `std.collections.vector.Vector[u32]` | per block, the block that takes its name, NONE for a block that stays |

## Functions

### dnit

```mach
pub fun dnit(t: *Threads) err[std.allocator.Error]
```

give back a threading's storage

### thread

```mach
pub fun thread(a: *std.allocator.Allocator, f: *Function) res[Threads, mirl.machine.layout.exit.Error]
```

the block each block that only jumps lands at

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `f` | the function, unchanged |
| **returns** | where each block's name goes, or why it was refused |

### resolve

```mach
pub fun resolve(t: *Threads, b: u32) u32
```

the block a name lands at

### removed

```mach
pub fun removed(t: *Threads, b: u32) bool
```

whether a block is bypassed

