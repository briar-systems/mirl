[mirl](../../README.md) / [ir](../README.md) / [debug](README.md) / **place**

# mirl.ir.debug.place

the source places of a module: the directory its files resolve against, files, locations, functions, scopes and
variable bindings

Source: [`src/ir/debug/place.mach`](../../../../src/ir/debug/place.mach)

| Functions | |
| :--- | :--- |
| [`state_directory`](#state_directory) | state the directory a relative file path of the table resolves against, the producer's compilation directory, in place of one stated before |
| [`directory`](#directory) | the directory a relative file path of the table resolves against, valid for the life of the table, none where its producer stated none |
| [`file`](#file) | the id of a source file, adding it when the table has not seen its path |
| [`path`](#path) | the path of a source file, valid for the life of the table |
| [`location`](#location) | add a source location |
| [`position`](#position) | where a source location is |
| [`reaches`](#reaches) | whether a position is at or past another in the same file |
| [`describe`](#describe) | describe a function as its source declares it |
| [`subprogram`](#subprogram) | how a function's source declares it |
| [`scope`](#scope) | add a scope |
| [`enclosure`](#enclosure) | what a scope is and the one it stands in |
| [`inlining`](#inlining) | the innermost inlining around code of a scope |
| [`bind`](#bind) | bind a source variable |
| [`variable`](#variable) | the variable a binding ties |

---

## Functions

### state_directory

```mach
pub fun state_directory(t: *Table, path: View) err[Error]
```

state the directory a relative file path of the table resolves against, the producer's compilation directory, in
place of one stated before

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `path` | the directory, which is copied |
| **returns** | ok, or why it was refused, the table left as it was unless only the release of the one before was refused |

### directory

```mach
pub fun directory(t: *Table) opt[View]
```

the directory a relative file path of the table resolves against, valid for the life of the table, none where its
producer stated none

### file

```mach
pub fun file(t: *Table, path: View) res[File, Error]
```

the id of a source file, adding it when the table has not seen its path

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `path` | the file's path, which is copied |
| **returns** | the one id for that path, or why it was refused |

### path

```mach
pub fun path(t: *Table, f: File) res[View, Error]
```

the path of a source file, valid for the life of the table

### location

```mach
pub fun location(t: *Table, p: Position) res[Location, Error]
```

add a source location

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `p` | where it is, in a file this table gave out |
| **returns** | its id, or why it was refused |

### position

```mach
pub fun position(t: *Table, l: Location) res[Position, Error]
```

where a source location is

### reaches

```mach
pub fun reaches(p: Position, from: Position) bool
```

whether a position is at or past another in the same file

| Parameter | |
| :--- | :--- |
| `p` | the position |
| `from` | the other |
| **returns** | whether `p` is in the file of `from`, on a later line or on its line from its column on |

### describe

```mach
pub fun describe(t: *Table, f: Subprogram) res[Routine, Error]
```

describe a function as its source declares it

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `f` | how it is declared, whose name is copied |
| **returns** | its id, or why it was refused |

### subprogram

```mach
pub fun subprogram(t: *Table, f: Routine) res[Subprogram, Error]
```

how a function's source declares it

### scope

```mach
pub fun scope(t: *Table, e: Enclosure) res[Scope, Error]
```

add a scope

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `e` | what it is and the scope it stands in, where the callee of an inlining is copied |
| **returns** | its id, or why it was refused |

### enclosure

```mach
pub fun enclosure(t: *Table, s: Scope) res[Enclosure, Error]
```

what a scope is and the one it stands in

### inlining

```mach
pub fun inlining(t: *Table, s: opt[Scope]) res[opt[Scope], Error]
```

the innermost inlining around code of a scope

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `s` | the scope the code stands in, or none for the function's own body |
| **returns** | the scope itself or the nearest one around it that is an inlining, or none for code of the function's own source |

### bind

```mach
pub fun bind(t: *Table, v: Variable) res[Binding, Error]
```

bind a source variable

| Parameter | |
| :--- | :--- |
| `t` | the table |
| `v` | the variable, whose name is copied |
| **returns** | its binding, or why it was refused |

### variable

```mach
pub fun variable(t: *Table, b: Binding) res[Variable, Error]
```

the variable a binding ties

