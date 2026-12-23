[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **names**

# mirl.ir.text.names

the names the text gives the values, blocks, types or members of one scope,
unique within it

every name is an ident: each byte of an entity's own name that is not a
letter, digit or `_` becomes `_`, and a name that starts with a digit takes
a leading `_`. an entity takes that name when no entity named before it took
it and no blocked name is it, and otherwise the name, `_` and the least
number from 1 that makes it unique. an unnamed entity takes `_` and the least
number not taken, counting on from the last number an unnamed entity took.

Source: [`src/ir/text/names.mach`](../../../../src/ir/text/names.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Names`](#names) | `rec` | the names given so far |
| [`Blocked`](#blocked) | `def` | a set of names no entity of a namer takes |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a namer that has given no names |
| [`blocked`](#blocked-1) | an empty set of blocked names |
| [`block`](#block) | add a name to a blocked set, which keeps a view of it |
| [`unblock`](#unblock) | give back a blocked set |
| [`ident`](#ident) | whether a name is an ident: a letter or `_`, then letters, digits and `_` |
| [`dnit`](#dnit) | give back everything the namer holds |
| [`reset`](#reset) | forget every name and start over for count entities |
| [`given`](#given) | whether entity id has been given a name |
| [`printed`](#printed) | the name entity id is printed by, empty until it is given one |
| [`give_at`](#give_at) | give entity id, which has no name of its own, the prefix and a number it states, such as its position, or the name `give` gives one with no name when another took that |
| [`give`](#give) | give entity id its name, by the rule above |

---

## Types

### Names

```mach
pub rec Names {
    a:       *std.allocator.Allocator;
    printed: std.collections.vector.Vector[View];
    taken:   std.collections.map.MapBy[View, bool];
    owned:   std.collections.vector.Vector[View];
    scratch: std.collections.vector.Vector[char];
    next:    u64;
    blocked: opt[*Blocked];
    prefix:  str;
}
```

the names given so far

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator the names made here are taken from |
| `printed` | `std.collections.vector.Vector[View]` | the name each entity is printed by, empty until it is given one |
| `taken` | `std.collections.map.MapBy[View, bool]` | every name given |
| `owned` | `std.collections.vector.Vector[View]` | the names made here, released with the namer |
| `scratch` | `std.collections.vector.Vector[char]` | where a candidate is spelled |
| `next` | `u64` | the least number an unnamed entity may take |
| `blocked` | `opt[*Blocked]` | names no entity takes, such as the symbols a value never shadows, none for none |
| `prefix` | `str` | what an unnamed entity's number follows |

### Blocked

```mach
pub def Blocked: std.collections.map.MapBy[View, bool]
```

a set of names no entity of a namer takes

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Names
```

a namer that has given no names

### blocked

```mach
pub fun blocked(a: *std.allocator.Allocator) Blocked
```

an empty set of blocked names

### block

```mach
pub fun block(b: *Blocked, v: View) err[std.allocator.Error]
```

add a name to a blocked set, which keeps a view of it

### unblock

```mach
pub fun unblock(b: *Blocked) err[std.allocator.Error]
```

give back a blocked set

### ident

```mach
pub fun ident(v: View) bool
```

whether a name is an ident: a letter or `_`, then letters, digits and `_`

### dnit

```mach
pub fun dnit(n: *Names) err[std.allocator.Error]
```

give back everything the namer holds

### reset

```mach
pub fun reset(n: *Names, count: usize) err[std.allocator.Error]
```

forget every name and start over for count entities

### given

```mach
pub fun given(n: *Names, id: u32) bool
```

whether entity id has been given a name

### printed

```mach
pub fun printed(n: *Names, id: u32) View
```

the name entity id is printed by, empty until it is given one

### give_at

```mach
pub fun give_at(n: *Names, id: u32, k: u64) err[std.allocator.Error]
```

give entity id, which has no name of its own, the prefix and a number it
states, such as its position, or the name `give` gives one with no name when
another took that

| Parameter | |
| :--- | :--- |
| `n` | the namer |
| `id` | the entity, not yet given a name |
| `k` | the number |
| **returns** | ok, or the allocator's refusal |

### give

```mach
pub fun give(n: *Names, id: u32, name: opt[View]) err[std.allocator.Error]
```

give entity id its name, by the rule above

| Parameter | |
| :--- | :--- |
| `n` | the namer |
| `id` | the entity, not yet given a name |
| `name` | its own name, which outlives the namer, or none |
| **returns** | ok, or the allocator's refusal |

