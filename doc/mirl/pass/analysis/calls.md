[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **calls**

# mirl.pass.analysis.calls

the call graph of a unit: the direct calls its functions make of functions the unit follows, and the strongly
connected groups of that graph

the unit follows a function that has a body here and that no other definition may stand for at link time, as a
replaceable one may. a weak instance is every definition of its name, so its body speaks for it. a call is direct
when its callee is the address of a function (`read.callee`).

the groups are found by one iterative walk (tarjan's) that takes the functions by index and closes each group as
the walk leaves its head, so every group closes after every group it calls: the closing order is bottom up, the
callees first. a group of more than one function, or of one that calls itself, is a recursion.

cost: linear in the unit's functions and the calls listed.

Source: [`src/pass/analysis/calls.mach`](../../../../src/pass/analysis/calls.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Calls`](#calls) | `rec` | the calls of each function of the unit the unit follows, function by function in index order |
| [`Groups`](#groups) | `rec` | the strongly connected groups of a call graph |

| Functions | |
| :--- | :--- |
| [`followed`](#followed) | whether the unit follows a function: it has a body here and no other definition may stand for it |
| [`init`](#init) | no calls, listed for no function yet |
| [`dnit`](#dnit) | give back the storage of a call graph |
| [`begin`](#begin) | begin listing the calls of the next function by index, every function of the unit begun in order |
| [`add`](#add) | list a call of `callee` by the function being listed |
| [`end`](#end) | end the listing once every function of a unit of `n` functions has begun |
| [`direct`](#direct) | the callee of a direct call the unit follows, none for any other instruction |
| [`of`](#of) | list the direct calls every function of the unit the unit follows makes of the functions it follows |
| [`counted`](#counted) | list the same edges as `of`, counting just the calls that name the function themselves |
| [`groups`](#groups-1) | the groups of the graph `c` lists over the functions of `m`, into `out`, which is empty |
| [`groups_init`](#groups_init) | no groups yet |
| [`groups_dnit`](#groups_dnit) | give back the storage of the groups |
| [`count`](#count) | how many groups there are |
| [`recursive`](#recursive) | whether a call from `caller` of `callee` is a recursion: both are in one group |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no function, and no group |

## Types

### Calls

```mach
pub rec Calls {
    first:   std.collections.vector.Vector[u32];
    callees: std.collections.vector.Vector[u32];
}
```

the calls of each function of the unit the unit follows, function by function in index order

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `std.collections.vector.Vector[u32]` | where each function's callees start in `callees`, then one past the last |
| `callees` | `std.collections.vector.Vector[u32]` | the callee of each call listed, as many times as it is called |

### Groups

```mach
pub rec Groups {
    group:  std.collections.vector.Vector[u32];
    order:  std.collections.vector.Vector[u32];
    starts: std.collections.vector.Vector[u32];
}
```

the strongly connected groups of a call graph

| Field | Type | |
| :--- | :--- | :--- |
| `group` | `std.collections.vector.Vector[u32]` | each function's group, numbered in the order the groups close, NONE for a function the unit does not follow |
| `order` | `std.collections.vector.Vector[u32]` | the functions the unit follows, group by group in the order the groups close |
| `starts` | `std.collections.vector.Vector[u32]` | where each group starts in `order`, then one past the last |

## Functions

### followed

```mach
pub fun followed(m: *Module, f: Function) bool
```

whether the unit follows a function: it has a body here and no other definition may stand for it

### init

```mach
pub fun init(a: *std.allocator.Allocator) Calls
```

no calls, listed for no function yet

### dnit

```mach
pub fun dnit(c: *Calls)
```

give back the storage of a call graph

### begin

```mach
pub fun begin(c: *Calls) err[std.allocator.Error]
```

begin listing the calls of the next function by index, every function of the unit begun in order

### add

```mach
pub fun add(c: *Calls, callee: Function) err[std.allocator.Error]
```

list a call of `callee` by the function being listed

### end

```mach
pub fun end(c: *Calls, n: usize) err[std.allocator.Error]
```

end the listing once every function of a unit of `n` functions has begun

### direct

```mach
pub fun direct(m: *Module, b: *Body, i: Instruction) opt[Function]
```

the callee of a direct call the unit follows, none for any other instruction

### of

```mach
pub fun of(m: *Module, out: *Calls) err[std.allocator.Error]
```

list the direct calls every function of the unit the unit follows makes of the functions it follows

### counted

```mach
pub fun counted(m: *Module, out: *Calls, sites: *std.collections.vector.Vector[u32]) err[std.allocator.Error]
```

list the same edges as `of`, counting just the calls that name the function themselves. a formed address can
feed several calls and other uses, so none of those calls replaces a reference counted by `named.of`

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `out` | where to list the calls |
| `sites` | count by callee of calls naming it from other functions, nil to omit |
| **returns** | ok or the allocation failure |

### groups

```mach
pub fun groups(a: *std.allocator.Allocator, m: *Module, c: *Calls, out: *Groups) err[std.allocator.Error]
```

the groups of the graph `c` lists over the functions of `m`, into `out`, which is empty

### groups_init

```mach
pub fun groups_init(a: *std.allocator.Allocator) Groups
```

no groups yet

### groups_dnit

```mach
pub fun groups_dnit(g: *Groups)
```

give back the storage of the groups

### count

```mach
pub fun count(g: *Groups) usize
```

how many groups there are

### recursive

```mach
pub fun recursive(g: *Groups, caller: Function, callee: Function) bool
```

whether a call from `caller` of `callee` is a recursion: both are in one group

