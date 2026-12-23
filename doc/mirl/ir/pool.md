[mirl](../README.md) / [ir](README.md) / **pool**

# mirl.ir.pool

storage a function body hands out in runs that stay where they are until
the body goes

an instruction's lists are runs of its body's pools, so making one
allocates only when a pool's last chunk runs out, and a list that grows
takes a new run and leaves the old one to the pool.

Source: [`src/ir/pool.mach`](../../../src/ir/pool.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pool`](#pool) | `rec` | a pool of entries of one type |
| [`Growing`](#growing) | `rec` | a list that grows in runs of a pool, each run it outgrows staying with the pool |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty pool |
| [`dnit`](#dnit) | give back a pool's chunks, and with them every run it gave out |
| [`ensure`](#ensure) | room for n entries in the last chunk, so the runs taken next, up to n entries in all, allocate nothing |
| [`claim`](#claim) | a run of n entries of the room `ensure` made, nil for none, its entries unset |
| [`take`](#take) | a run of n entries, nil for none, its entries unset |
| [`nothing`](#nothing) | a list with no entries and no run |
| [`reserve`](#reserve) | room in a list for n entries more, its entries moved to a longer run of the pool when its own is too short |
| [`push`](#push) | an entry put at the end of a list |

---

## Types

### Pool

```mach
pub rec Pool[T] {
    a:      *std.allocator.Allocator;
    chunks: std.collections.vector.Vector[Slice[T]];
    left:   usize;
}
```

a pool of entries of one type

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its chunks are taken from |
| `chunks` | `std.collections.vector.Vector[Slice[T]]` | its chunks, the last one the runs are taken from |
| `left` | `usize` | how many entries the last chunk has left |

### Growing

```mach
pub rec Growing[T] {
    data: *T;
    len:  usize;
    cap:  usize;
}
```

a list that grows in runs of a pool, each run it outgrows staying with the
pool

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `*T` | its first entry |
| `len` | `usize` | how many entries it has |
| `cap` | `usize` | how many entries its run holds |

## Functions

### init

```mach
pub fun init[T](a: *std.allocator.Allocator) Pool[T]
```

an empty pool

### dnit

```mach
pub fun dnit[T](p: *Pool[T]) err[std.allocator.Error]
```

give back a pool's chunks, and with them every run it gave out

### ensure

```mach
pub fun ensure[T](p: *Pool[T], n: usize) err[std.allocator.Error]
```

room for n entries in the last chunk, so the runs taken next, up to n
entries in all, allocate nothing

### claim

```mach
pub fun claim[T](p: *Pool[T], n: usize) *T
```

a run of n entries of the room `ensure` made, nil for none, its entries unset

### take

```mach
pub fun take[T](p: *Pool[T], n: usize) res[*T, std.allocator.Error]
```

a run of n entries, nil for none, its entries unset

### nothing

```mach
pub fun nothing[T]() Growing[T]
```

a list with no entries and no run

### reserve

```mach
pub fun reserve[T](p: *Pool[T], l: *Growing[T], n: usize) err[std.allocator.Error]
```

room in a list for n entries more, its entries moved to a longer run of the
pool when its own is too short

### push

```mach
pub fun push[T](p: *Pool[T], l: *Growing[T], x: T) err[std.allocator.Error]
```

an entry put at the end of a list

