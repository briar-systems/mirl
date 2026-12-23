[mirl](../../README.md) / [ir](../README.md) / [debug](README.md) / **entry**

# mirl.ir.debug.entry

the debug types of a module: declaring, defining, linking pointees and reading

an entry is declared under its key before its members are walked, so a walk
that reaches the entry again finds it and stops. a pointer names its pointee
by key, and pointees are linked once at the end, each to the one entry
described under that key. an entry another module describes is complete
once declared, and names that module's description by its key alone.

Source: [`src/ir/debug/entry.mach`](../../../../src/ir/debug/entry.mach)

Uses types from [`mirl.ir.type.table`](../type/table.md).

| Functions | |
| :--- | :--- |
| [`find`](#find) | the entry described under a key, or none |
| [`declare`](#declare) | the entry for a key, inserting it open when the table has not seen the key |
| [`define`](#define) | give an open entry its members |
| [`pending`](#pending) | the key of the first pointee no entry is described under yet, or none |
| [`finish`](#finish) | link every pointee and confirm every entry is defined, before a producer reads |
| [`key`](#key) | the key of an entry, its identity across modules |
| [`home`](#home) | which module describes an entry |
| [`name`](#name) | the source name of an entry, empty for an anonymous type |
| [`kind`](#kind) | the kind of an entry |
| [`defined`](#defined) | whether an entry is defined, or declared and not yet given its members |
| [`shape`](#shape) | the full description of a defined entry |
| [`layout`](#layout) | the ir type a structure, union or tagged union is laid out as |
| [`pointee`](#pointee) | the entry a pointer's pointee is linked to |

---

## Functions

### find

```mach
pub fun find(t: *Table, key: View) opt[Type]
```

the entry described under a key, or none

### declare

```mach
pub fun declare(t: *Table, types: *mirl.ir.type.table.Table, e: Entry) res[Declared, Error]
```

the entry for a key, inserting it open when the table has not seen the key

the caller walks the members of a fresh entry and then defines it. a base or
pointer entry is complete once declared.

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `types` | the module's ir type table, which an aggregate's layout is read from |
| `e` | the entry, whose names are copied |
| **returns** | the fresh or known entry, or why it was refused |

### define

```mach
pub fun define(t: *Table, types: *mirl.ir.type.table.Table, ty: Type, shape: Shape) err[Error]
```

give an open entry its members

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `types` | the module's ir type table, which each member's field is read from |
| `ty` | the open entry |
| `shape` | its description, of the kind it was declared as, whose lists are copied |
| **returns** | ok, or why it was refused |

### pending

```mach
pub fun pending(t: *Table) opt[View]
```

the key of the first pointee no entry is described under yet, or none

every pointer up to it is linked on the way. the caller describes the key it
is given and asks again, until none is left.

### finish

```mach
pub fun finish(t: *Table) err[Error]
```

link every pointee and confirm every entry is defined, before a producer reads

| Parameter | |
| :--- | :--- |
| `t` | the table |
| **returns** | ok, or the first pointee or open entry left |

### key

```mach
pub fun key(t: *Table, ty: Type) res[View, Error]
```

the key of an entry, its identity across modules

### home

```mach
pub fun home(t: *Table, ty: Type) res[Home, Error]
```

which module describes an entry

### name

```mach
pub fun name(t: *Table, ty: Type) res[View, Error]
```

the source name of an entry, empty for an anonymous type

### kind

```mach
pub fun kind(t: *Table, ty: Type) res[Kind, Error]
```

the kind of an entry

### defined

```mach
pub fun defined(t: *Table, ty: Type) res[bool, Error]
```

whether an entry is defined, or declared and not yet given its members

### shape

```mach
pub fun shape(t: *Table, ty: Type) res[Shape, Error]
```

the full description of a defined entry

### layout

```mach
pub fun layout(t: *Table, ty: Type) res[mirl.ir.type.table.Type, Error]
```

the ir type a structure, union or tagged union is laid out as

### pointee

```mach
pub fun pointee(t: *Table, ty: Type) res[Type, Error]
```

the entry a pointer's pointee is linked to

