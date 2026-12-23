[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **item**

# mirl.ir.text.item

printing a module: its header, typedefs, debug table, globals and functions

an instruction is spelled from its opcode's row alone, and a literal's type
from the rules of that row, so a new row prints with no change here.

Source: [`src/ir/text/item.mach`](../../../../src/ir/text/item.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Part`](#part) | `rec` | a part of a module written as a text another module binds (`mirl.ir.text.parse.Into.bind`): the functions chosen into it with their bodies, every typedef and debug entry their text names, and each symbol they name and the part does not hold as the declaration of one another module defines |

| Functions | |
| :--- | :--- |
| [`print`](#print) | write the text of a module |
| [`print_noted`](#print_noted) | write the text of a module with the comments read beside it, as `fmt` writes a file back |
| [`fill`](#fill) | write how a place is filled past its piece |
| [`flagged`](#flagged) | write a decorator for each flag an instruction carries, in the order of `Flags`, which the ir text and the machine text share |
| [`metadata`](#metadata) | write the location, debug scope and debug bindings of an instruction, each left out when empty |
| [`part_begin`](#part_begin) | begin a part of module m in `pt`, nothing chosen |
| [`part_end`](#part_end) | give back a part's storage |
| [`part_try`](#part_try) | try function f: its text written nowhere, gathering what it names |
| [`part_tried`](#part_tried) | the ids of `kind` (FUNCTIONS or GLOBALS) the function on trial named that no chosen function named |
| [`part_keep`](#part_keep) | choose the function on trial, f |
| [`part_reset`](#part_reset) | give back every function the part chose and everything gathered, so the part is begun again on the same module |
| [`part_drop`](#part_drop) | give back what the function on trial gathered |
| [`part_count`](#part_count) | how many functions the part holds |
| [`part_named`](#part_named) | the ids of `kind` (FUNCTIONS or GLOBALS) the part's text names, complete once it is written |
| [`part_holds`](#part_holds) | whether the part holds function f with its body |
| [`part_write`](#part_write) | write the part to w: first written nowhere until the typedefs, debug entries and declarations name nothing more, then the typedefs, the debug entries, the declarations and the chosen functions |

---

## Types

### Part

```mach
pub rec Part {
    p:       Printer;
    g:       Gathered;
    taken:   std.collections.vector.Vector[bool];
    chosen:  std.collections.vector.Vector[Function];
    kept:    [printer.KINDS]usize;
    nowhere: std.io.writer.Writer;
}
```

a part of a module written as a text another module binds (`mirl.ir.text.parse.Into.bind`): the functions chosen into
it with their bodies, every typedef and debug entry their text names, and each symbol they name and the part does not
hold as the declaration of one another module defines. a function is tried before it is chosen: writing it gathers
what it names, which the chooser reads, then keeps or gives back. a part is made in place, since its printer points
into it

| Field | Type | |
| :--- | :--- | :--- |
| `p` | `Printer` | the printer, writing nowhere while the part is gathered |
| `g` | `Gathered` | what the chosen functions and the one on trial name |
| `taken` | `std.collections.vector.Vector[bool]` | whether each function is chosen |
| `chosen` | `std.collections.vector.Vector[Function]` | the functions chosen, in the order they were |
| `kept` | `[printer.KINDS]usize` | per kind, how many names the chosen functions gathered, past which the trial's are |
| `nowhere` | `std.io.writer.Writer` | the writer that drops what it is given |

## Functions

### print

```mach
pub fun print(w: *std.io.writer.Writer, m: *Module) err[Error]
```

write the text of a module

| Parameter | |
| :--- | :--- |
| `w` | the writer the text goes to |
| `m` | the module |
| **returns** | ok, or the first failure, after which nothing more was written |

### print_noted

```mach
pub fun print_noted(w: *std.io.writer.Writer, m: *Module, body: bool, kept: *Notes) err[Error]
```

write the text of a module with the comments read beside it, as `fmt`
writes a file back

| Parameter | |
| :--- | :--- |
| `w` | the writer the text goes to |
| `m` | the module |
| `body` | write it as a body, with no version statement |
| `kept` | the comments its text was read with, nil for none |
| **returns** | ok, or the first failure, after which nothing more was written |

### fill

```mach
pub fun fill(p: *Printer, f: Fill)
```

write how a place is filled past its piece

### flagged

```mach
pub fun flagged(p: *Printer, f: Flags)
```

write a decorator for each flag an instruction carries, in the order of
`Flags`, which the ir text and the machine text share

| Parameter | |
| :--- | :--- |
| `p` | the printer |
| `f` | the flags |

### metadata

```mach
pub fun metadata(p: *Printer, md: Metadata)
```

write the location, debug scope and debug bindings of an instruction, each
left out when empty

### part_begin

```mach
pub fun part_begin(pt: *Part, m: *Module) err[Error]
```

begin a part of module m in `pt`, nothing chosen

### part_end

```mach
pub fun part_end(pt: *Part)
```

give back a part's storage

### part_try

```mach
pub fun part_try(pt: *Part, f: Function) err[Error]
```

try function f: its text written nowhere, gathering what it names. the functions and globals it names that no chosen
function named are then `part_tried`'s

### part_tried

```mach
pub fun part_tried(pt: *Part, kind: usize) Slice[u32]
```

the ids of `kind` (FUNCTIONS or GLOBALS) the function on trial named that no chosen function named

### part_keep

```mach
pub fun part_keep(pt: *Part, f: Function) err[Error]
```

choose the function on trial, f

### part_reset

```mach
pub fun part_reset(pt: *Part)
```

give back every function the part chose and everything gathered, so the part is begun again on the same module

### part_drop

```mach
pub fun part_drop(pt: *Part)
```

give back what the function on trial gathered

### part_count

```mach
pub fun part_count(pt: *Part) usize
```

how many functions the part holds

### part_named

```mach
pub fun part_named(pt: *Part, kind: usize) Slice[u32]
```

the ids of `kind` (FUNCTIONS or GLOBALS) the part's text names, complete once it is written

### part_holds

```mach
pub fun part_holds(pt: *Part, f: Function) bool
```

whether the part holds function f with its body

### part_write

```mach
pub fun part_write(pt: *Part, w: *std.io.writer.Writer) err[Error]
```

write the part to w: first written nowhere until the typedefs, debug entries and declarations name nothing more, then
the typedefs, the debug entries, the declarations and the chosen functions. everything written is the part's from then
on, so `part_drop` gives none of it back

