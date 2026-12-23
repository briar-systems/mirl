[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **line**

# mirl.target.wasm.line

the line records of a module's code, stated on mink's object

a module whose debug table states a source file states each change of
source location along a function's code as a row at the offset in the body
where the code of the instruction it was built for begins, an instruction
with no location stated as line 0 of the first file, never as a
neighbour's, as the register families' handover states it. every row lies
at the start of an instruction, as tool-conventions' Dwarf.md ("code
addresses") requires of a code address. once mink's object is made its file
table is the module's files in table order, and each defined function's
body is one line sequence over the text section mink's conversion makes of
it, from the start of the body to its end.

mink lowers the records as wasm's registration names: a DWARF 5 line table
in the .debug_line custom section, as Dwarf.md embeds each DWARF section,
its addresses offsets in the code section, which mink writes as function
offsets its link relocates. mink lowers line records in a relocatable
object alone, where those relocations give them their code offsets, and
refuses a module of any other kind that holds one, so a final module states
none.

Source: [`src/target/wasm/line.mach`](../../../../src/target/wasm/line.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Row`](#row) | `rec` | a change of source location in a function's body |
| [`Body`](#body) | `rec` | the rows of one defined function's body |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back what a body's rows hold |
| [`stated`](#stated) | whether a module states line records: the build asks for debug information and its debug table states a source file |
| [`state`](#state) | the location `loc` stated at offset `at` after `rows`, none when it is the location the rows last state |
| [`records`](#records) | state the line records of a module's bodies on its relocatable object |

---

## Types

### Row

```mach
pub rec Row {
    at:       u64;
    location: opt[Location];
}
```

a change of source location in a function's body

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | the offset in the body where the code it describes begins |
| `location` | `opt[Location]` | the location, none for code with none |

### Body

```mach
pub rec Body {
    rows: std.collections.vector.Vector[Row];
    size: u64;
}
```

the rows of one defined function's body

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `std.collections.vector.Vector[Row]` | its rows, in ascending offset order |
| `size` | `u64` | the bytes of the body, its locals vector and its code |

## Functions

### dnit

```mach
pub fun dnit(b: *Body)
```

give back what a body's rows hold

### stated

```mach
pub fun stated(m: *Module, debug: bool) bool
```

whether a module states line records: the build asks for debug information and its debug table states a source
file

### state

```mach
pub fun state(rows: *std.collections.vector.Vector[Row], at: u64, loc: opt[Location]) err[std.allocator.Error]
```

the location `loc` stated at offset `at` after `rows`, none when it is the
location the rows last state. a row at the offset the last one is at
replaces it, as no code lies between them

### records

```mach
pub fun records(a: *std.allocator.Allocator, m: *Module, stated: bool, bodies: *std.collections.vector.Vector[Body], o: *mink.model.object.Object) err[Error]
```

state the line records of a module's bodies on its relocatable object

| Parameter | |
| :--- | :--- |
| `a` | the allocator the working table takes |
| `m` | the module |
| `stated` | whether it states line records (`stated`) |
| `bodies` | per defined function, in definition order, the rows of its body |
| `o` | the object mink's conversion made of the module, whose function entries with a body are the defined functions in that order |
| **returns** | ok, or why not: storage refused, a file, sequence or row the object refused, or function bodies of the object that do not match the module's |

