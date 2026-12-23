[mirl](../../README.md) / [ir](../README.md) / [debug](README.md) / **table**

# mirl.ir.debug.table

the debug table of one module: its storage, its refusals and the copies it owns

Source: [`src/ir/debug/table.mach`](../../../../src/ir/debug/table.mach)

Uses types from [`mirl.ir.type.table`](../type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the table refused a request |
| [`Disagree`](#disagree) | `rec` | a member laid out other than its owner's field |
| [`Node`](#node) | `rec` | one debug type |
| [`Table`](#table) | `rec` | the debug table of one module |

| Functions | |
| :--- | :--- |
| [`init`](#init) | create an empty table |
| [`dnit`](#dnit) | release every copy, list and index the table holds |
| [`copy_members`](#copy_members) | a copy of the members whose list and names the table owns |
| [`members_dnit`](#members_dnit) | give back the names of members, then their list |
| [`copy_cases`](#copy_cases) | a copy of the cases whose list and names the table owns |
| [`cases_dnit`](#cases_dnit) | give back the names of cases, then their list |
| [`copy_enumerators`](#copy_enumerators) | a copy of the enumerators whose list and names the table owns |
| [`enumerators_dnit`](#enumerators_dnit) | give back the names of enumerators, then their list |
| [`shape_dnit`](#shape_dnit) | give back what a shape owns |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    types: mirl.ir.type.table.Error;
    empty;
    width;
    unknown:  Type;
    file:     File;
    location: Location;
    scope:    Scope;
    binding:  Binding;
    routine:  Routine;
    origin;
    local:    Scope;
    kind:     Kind;
    conflict: Type;
    defined:  Type;
    open:     Type;
    layout:   mirl.ir.type.table.Kind;
    field:    u32;
    agree:    Disagree;
    carried:  u32;
    pointee:  View;
    pending:  Type;
    outside:  Kind;
}
```

why the table refused a request

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `types` | `mirl.ir.type.table.Error` | the ir type table refused a read of a layout |
| `empty` |  | a key, path, callee or function's source name that is an empty name |
| `width` |  | a base type of width zero |
| `unknown` | `Type` | a debug type this table did not give out |
| `file` | `File` | a file this table did not give out |
| `location` | `Location` | a location this table did not give out |
| `scope` | `Scope` | a scope this table did not give out |
| `binding` | `Binding` | a binding this table did not give out |
| `routine` | `Routine` | a function description this table did not give out |
| `origin` |  | a block or variable names an origin that is a copy itself, or a block one that is an inlining |
| `local` | `Scope` | a parameter is declared in this scope, which is a block |
| `kind` | `Kind` | the entry is of this kind, not the one the request needs |
| `conflict` | `Type` | the key already names this entry, described otherwise |
| `defined` | `Type` | this entry is already defined |
| `open` | `Type` | this entry was declared and never defined |
| `layout` | `mirl.ir.type.table.Kind` | the ir type it is laid out as is of this kind, not the one it needs |
| `field` | `u32` | a member names this field, which its layout does not have |
| `agree` | `Disagree` | a member of an entry is laid out other than its owner's field |
| `carried` | `u32` | the case at this index has a payload in a field of the layout that is no union |
| `pointee` | `View` | no entry is described under this pointee key |
| `pending` | `Type` | this pointer's pointee is not linked yet |
| `outside` | `Kind` | an entry of this kind is described outside the module, which only a structure, union or tagged union can be |

### Disagree

```mach
pub rec Disagree {
    owner: Type;
    field: u32;
}
```

a member laid out other than its owner's field

| Field | Type | |
| :--- | :--- | :--- |
| `owner` | `Type` | the entry being defined |
| `field` | `u32` | the field of the owner's layout the member names |

### Node

```mach
pub rec Node {
    key:     View;
    name:    View;
    layout:  opt[mirl.ir.type.table.Type];
    shape:   Shape;
    defined: bool;
    home:    Home;
}
```

one debug type

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `View` | its identity across modules |
| `name` | `View` | its source name |
| `layout` | `opt[mirl.ir.type.table.Type]` | the ir type an aggregate is laid out as, or none |
| `shape` | `Shape` | its description, empty until defined |
| `defined` | `bool` | whether its members are given |
| `home` | `Home` | which module describes it |

### Table

```mach
pub rec Table {
    a:         *std.allocator.Allocator;
    nodes:     std.collections.vector.Vector[Node];
    keys:      std.collections.map.MapBy[View, Type];
    pointers:  std.collections.vector.Vector[Type];
    linked:    usize;
    directory: opt[View];
    files:     std.collections.vector.Vector[View];
    paths:     std.collections.map.MapBy[View, File];
    positions: std.collections.vector.Vector[Position];
    routines:  std.collections.vector.Vector[Subprogram];
    scopes:    std.collections.vector.Vector[Enclosure];
    bindings:  std.collections.vector.Vector[Variable];
}
```

the debug table of one module

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator every copy and list is taken from |
| `nodes` | `std.collections.vector.Vector[Node]` | the debug types, indexed by id |
| `keys` | `std.collections.map.MapBy[View, Type]` | each debug type by its key |
| `pointers` | `std.collections.vector.Vector[Type]` | the pointer entries in the order they were declared |
| `linked` | `usize` | how many of `pointers` have their pointee linked |
| `directory` | `opt[View]` | the directory a relative file path resolves against, as its producer stated it, or none |
| `files` | `std.collections.vector.Vector[View]` | the file paths, indexed by id |
| `paths` | `std.collections.map.MapBy[View, File]` | each file by its path |
| `positions` | `std.collections.vector.Vector[Position]` | the locations, indexed by id |
| `routines` | `std.collections.vector.Vector[Subprogram]` | the functions as their source declares them, indexed by id |
| `scopes` | `std.collections.vector.Vector[Enclosure]` | the scopes, indexed by id, each after its parent and its origin |
| `bindings` | `std.collections.vector.Vector[Variable]` | the variable bindings, indexed by id |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Table
```

create an empty table

| Parameter | |
| :--- | :--- |
| `a` | the allocator the table takes its storage from |
| **returns** | the table, owning nothing until the first entry |

### dnit

```mach
pub fun dnit(t: *Table) err[std.allocator.Error]
```

release every copy, list and index the table holds

| Parameter | |
| :--- | :--- |
| `t` | the table |
| **returns** | ok, or the allocator's refusal of the first release that failed |

### copy_members

```mach
pub fun copy_members(a: *std.allocator.Allocator, s: Slice[Member]) res[Slice[Member], std.allocator.Error]
```

a copy of the members whose list and names the table owns

### members_dnit

```mach
pub fun members_dnit(a: *std.allocator.Allocator, s: Slice[Member]) err[std.allocator.Error]
```

give back the names of members, then their list

### copy_cases

```mach
pub fun copy_cases(a: *std.allocator.Allocator, s: Slice[Case]) res[Slice[Case], std.allocator.Error]
```

a copy of the cases whose list and names the table owns

### cases_dnit

```mach
pub fun cases_dnit(a: *std.allocator.Allocator, s: Slice[Case]) err[std.allocator.Error]
```

give back the names of cases, then their list

### copy_enumerators

```mach
pub fun copy_enumerators(a: *std.allocator.Allocator, s: Slice[Enumerator]) res[Slice[Enumerator], std.allocator.Error]
```

a copy of the enumerators whose list and names the table owns

### enumerators_dnit

```mach
pub fun enumerators_dnit(a: *std.allocator.Allocator, s: Slice[Enumerator]) err[std.allocator.Error]
```

give back the names of enumerators, then their list

### shape_dnit

```mach
pub fun shape_dnit(a: *std.allocator.Allocator, s: *Shape) err[std.allocator.Error]
```

give back what a shape owns

