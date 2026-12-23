[mirl](../README.md) / [base](README.md) / **slice**

# mirl.base.slice

owned copies of slices and byte views, their comparison and hashing, and
vectors filled with one value

Source: [`src/base/slice.mach`](../../../src/base/slice.mach)

| Functions | |
| :--- | :--- |
| [`copy`](#copy) | a copy of a slice the caller owns, with nil data when it is empty |
| [`fill`](#fill) | push n copies of x onto a vector, taking the room for them at once |
| [`reset`](#reset) | make a vector hold exactly n copies of x, whatever it held before: the reset of a vector a walk reuses, where `fill` would keep what an earlier walk left in front of the copies |
| [`free`](#free) | give back a slice copied by `copy` |
| [`copy_view`](#copy_view) | a copy of a byte view the caller owns |
| [`view_free`](#view_free) | give back a byte view copied by `copy_view` |
| [`copy_views`](#copy_views) | a copy of a list of byte views the caller owns, the list and every view |
| [`views_dnit`](#views_dnit) | give back a list of byte views copied by `copy_views` |
| [`mix`](#mix) | fold one word into the running fnv-1a hash h |
| [`hash_view`](#hash_view) | fold the bytes of a view into the running fnv-1a hash h |

---

## Functions

### copy

```mach
pub fun copy[T](a: *std.allocator.Allocator, s: Slice[T]) res[Slice[T], std.allocator.Error]
```

a copy of a slice the caller owns, with nil data when it is empty

### fill

```mach
pub fun fill[T](v: *std.collections.vector.Vector[T], n: usize, x: T) err[std.allocator.Error]
```

push n copies of x onto a vector, taking the room for them at once

### reset

```mach
pub fun reset[T](v: *std.collections.vector.Vector[T], n: usize, x: T) err[std.allocator.Error]
```

make a vector hold exactly n copies of x, whatever it held before: the reset of a vector a walk reuses, where `fill`
would keep what an earlier walk left in front of the copies

### free

```mach
pub fun free[T](a: *std.allocator.Allocator, s: Slice[T]) err[std.allocator.Error]
```

give back a slice copied by `copy`

### copy_view

```mach
pub fun copy_view(a: *std.allocator.Allocator, v: View) res[View, std.allocator.Error]
```

a copy of a byte view the caller owns

### view_free

```mach
pub fun view_free(a: *std.allocator.Allocator, v: View) err[std.allocator.Error]
```

give back a byte view copied by `copy_view`

### copy_views

```mach
pub fun copy_views(a: *std.allocator.Allocator, s: Slice[View]) res[Slice[View], std.allocator.Error]
```

a copy of a list of byte views the caller owns, the list and every view

### views_dnit

```mach
pub fun views_dnit(a: *std.allocator.Allocator, s: Slice[View]) err[std.allocator.Error]
```

give back a list of byte views copied by `copy_views`

### mix

```mach
pub fun mix(h: u64, w: u64) u64
```

fold one word into the running fnv-1a hash h

### hash_view

```mach
pub fun hash_view(h: u64, v: View) u64
```

fold the bytes of a view into the running fnv-1a hash h

