[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **printer**

# mirl.ir.text.printer

the printer's state and the pieces every statement of the text is written from

a printer keeps the first failure, after which every write is skipped, so a
caller reads one outcome at the end. it names the module's structure and
union types and their members once, before anything is written, and keeps
the symbol names, which no value prints by.

Source: [`src/ir/text/printer.mach`](../../../../src/ir/text/printer.mach)

Uses types from [`mirl.ir.debug.record`](../debug/record.md), [`mirl.ir.debug.table`](../debug/table.md), [`mirl.ir.module`](../module.md), [`mirl.ir.opcode.row`](../opcode/row.md), [`mirl.ir.text.names`](names.md), [`mirl.ir.type.calling`](../type/calling.md), [`mirl.ir.type.table`](../type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the text could not be written or compared |
| [`Printer`](#printer) | `rec` | one printing of a module |
| [`Gathered`](#gathered) | `rec` | the names a printing of part of a module wrote, so the rest of the part writes what they name and nothing else: per kind a mark per id and the ids in the order they were marked, so the marks made since a count can be given back |

| Functions | |
| :--- | :--- |
| [`describe`](#describe) | what refused the text, as a reader of the failure is told it |
| [`init`](#init) | a printer of m to w, its names not yet given |
| [`dnit`](#dnit) | give back the printer's storage |
| [`gathered_init`](#gathered_init) | nothing gathered, storage from a |
| [`gathered_dnit`](#gathered_dnit) | give back what was gathered |
| [`gathered`](#gathered-1) | whether id `id` of `kind` was named |
| [`gathered_back`](#gathered_back) | give back every mark of `kind` past the first `count` its list holds |
| [`gathered_sort`](#gathered_sort) | put the types and the debug table's entries gathered in the order of their ids, which is the order they are written in |
| [`statements`](#statements) | how many statements of `kind` are written, of `count` the module holds: every one, but where the printer gathers those named so far, which writing one may add to |
| [`statement`](#statement) | the id of statement `i` of those of `kind` written |
| [`prepare`](#prepare) | give the module's types and members their names and keep its symbol names, before anything is written |
| [`named`](#named) | whether a type is a structure or union, which prints by its name |
| [`member_name`](#member_name) | the name a member of a structure or union prints by |
| [`header`](#header) | write the version, the target and the language statements, which every text begins with, the language when the module states one |
| [`ok`](#ok) | whether every write so far has succeeded |
| [`fail`](#fail) | keep the first failure |
| [`from_ir`](#from_ir) | a read of the module, or none after keeping its refusal |
| [`from_types`](#from_types) | a read of the type table, or none after keeping its refusal |
| [`from_debug`](#from_debug) | a read of the debug table, or none after keeping its refusal |
| [`bytes`](#bytes) | write bytes as they are |
| [`text`](#text) | write a string of the source as it is |
| [`byte`](#byte) | write one byte |
| [`newline`](#newline) | end the line, after the trailing comments of the anchor it belongs to |
| [`anchor`](#anchor) | write the comments of an anchor that stand on lines of their own, each at the indent, and take the anchor as the one whose trailing comments end the next line, nothing when the printing has no notes |
| [`noted`](#noted) | whether an anchor has comments of its own, which a statement written on one line then spreads over its lines to stand beside |
| [`number`](#number) | write a number in decimal |
| [`wide`](#wide) | write a number of any width, its words low first, in hex |
| [`path`](#path) | whether a name is a path: idents joined by single dots |
| [`string`](#string) | write a quoted string, escaping what the grammar escapes |
| [`convention`](#convention) | write the convention a signature names, by its row's spelling |
| [`name`](#name) | write a name, bare when it is a path and quoted otherwise |
| [`word`](#word) | write a name held as a string of the source, such as a row's |
| [`entry`](#entry) | write a debug entry's name, its kind's letter and its position |
| [`stated_ref`](#stated_ref) | write the label of a declaration a call states its callee keeps |
| [`file_ref`](#file_ref) | write the name of a source file |
| [`location_ref`](#location_ref) | write the name of a source location |
| [`scope_ref`](#scope_ref) | write the name of a debug scope |
| [`dtype_ref`](#dtype_ref) | write the name of a debug type |
| [`routine_ref`](#routine_ref) | write the name of a function's description |
| [`variable_ref`](#variable_ref) | write the name of a variable binding |
| [`symbol`](#symbol) | write the name of a function or global |
| [`results`](#results) | write a signature's results: nothing for none, one bare, several in parentheses |
| [`variadic`](#variadic) | write the `...` that ends a variadic signature's parameters, after a comma where it has any |
| [`parameter`](#parameter) | write a parameter of a signature: its type and its extension |
| [`ty`](#ty) | write the name of a type |
| [`plain_pointer`](#plain_pointer) | whether a type is `ptr`, the pointer of address space 0, which an address literal has when nothing states another |
| [`constant_type`](#constant_type) | the type a constant has |
| [`literal`](#literal) | write a constant as a literal, stating its type with `::`, or before its braces for an aggregate or its string for a run of bytes, unless its place gives it that type |
| [`typedefs`](#typedefs) | write every typedef: each structure or union, its members and their offsets |
| [`apart`](#apart) | start a block of lines that stands apart, a blank line before it unless one was just written |
| [`decorated`](#decorated) | close a decorator and put what it marks on the next line at the indent, so each decorator stands on a line of its own directly above what it marks |
| [`decorator`](#decorator) | write a decorator whole, its text from its path through its arguments, on a line of its own |
| [`closed`](#closed) | close a decorator's arguments and the decorator |
| [`written`](#written) | note a line written that is not blank |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `VERSION` | `str` | `$mach.project.version` | the version of mirl the text is written by and read by |
| `TYPES` | `usize` | `0` | the kinds of name a part of a module gathers, each numbered apart: structure and union types, the debug table's files, locations, types, functions, scopes and variables, then the module's functions, globals and the declarations calls state |
| `FILES` | `usize` | `1` |  |
| `LOCATIONS` | `usize` | `2` |  |
| `DTYPES` | `usize` | `3` |  |
| `ROUTINES` | `usize` | `4` |  |
| `SCOPES` | `usize` | `5` |  |
| `VARIABLES` | `usize` | `6` |  |
| `FUNCTIONS` | `usize` | `7` |  |
| `GLOBALS` | `usize` | `8` |  |
| `STATED` | `usize` | `9` |  |
| `KINDS` | `usize` | `10` |  |

## Types

### Error

```mach
pub tag Error: u8 {
    write:  WriteError;
    alloc:  std.allocator.Error;
    ir:     mirl.ir.module.Error;
    types:  mirl.ir.type.table.Error;
    debug:  mirl.ir.debug.table.Error;
    opcode: mirl.ir.opcode.row.Opcode;
    form:   str;
}
```

why the text could not be written or compared

| Case | Payload | |
| :--- | :--- | :--- |
| `write` | `WriteError` | the writer refused the text |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `ir` | `mirl.ir.module.Error` | the module refused a read |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read |
| `debug` | `mirl.ir.debug.table.Error` | the debug table refused a read |
| `opcode` | `mirl.ir.opcode.row.Opcode` | an instruction names an opcode with no row |
| `form` | `str` | a fact of a form written through this printer that the form's rows do not have, such as a register |

### Printer

```mach
pub rec Printer {
    w:       *std.io.writer.Writer;
    m:       *Module;
    failed:  opt[Error];
    values:  mirl.ir.text.names.Names;
    blocks:  mirl.ir.text.names.Names;
    types:   mirl.ir.text.names.Names;
    members: std.collections.vector.Vector[Slice[View]];
    owned:   std.collections.vector.Vector[View];
    symbols: mirl.ir.text.names.Blocked;
    words:   mirl.ir.text.names.Blocked;
    labels:  mirl.ir.text.names.Blocked;
    blank:   bool;
    body:    bool;
    notes:   *Notes;
    trail:   opt[Anchor];
    known:   std.collections.vector.Vector[opt[Type]];
    actual:  std.collections.vector.Vector[opt[Type]];
    settled: std.collections.vector.Vector[bool];
    gather:  *Gathered;
}
```

one printing of a module

| Field | Type | |
| :--- | :--- | :--- |
| `w` | `*std.io.writer.Writer` | the writer the text goes to |
| `m` | `*Module` | the module printed |
| `failed` | `opt[Error]` | the first failure, none while every write has succeeded |
| `values` | `mirl.ir.text.names.Names` | the names of the values of the function being printed |
| `blocks` | `mirl.ir.text.names.Names` | the names of its blocks |
| `types` | `mirl.ir.text.names.Names` | the name of each structure or union type, by type id |
| `members` | `std.collections.vector.Vector[Slice[View]]` | the names of each one's members, by type id, empty for another type |
| `owned` | `std.collections.vector.Vector[View]` | the member names made here, released with the printer |
| `symbols` | `mirl.ir.text.names.Blocked` | the symbol names of the module and the literal words, which no value takes |
| `words` | `mirl.ir.text.names.Blocked` | the type words no type name takes |
| `labels` | `mirl.ir.text.names.Blocked` | the words that follow a terminator's targets, which no block takes |
| `blank` | `bool` | the last line written was blank, so a function needs none before it |
| `body` | `bool` | the text is a body, which writes no version statement |
| `notes` | `*Notes` | the comments to write beside what they were written beside, nil for none |
| `trail` | `opt[Anchor]` | the anchor whose trailing comments end the line being written |
| `known` | `std.collections.vector.Vector[opt[Type]]` | the types the operands of the instruction being written are known to have, by position |
| `actual` | `std.collections.vector.Vector[opt[Type]]` | the types its literal operands have of themselves, by position |
| `settled` | `std.collections.vector.Vector[bool]` | whether its place gives each operand its type, by position |
| `gather` | `*Gathered` | where the names written are gathered (a part of the module, `Gathered`), nil for none |

### Gathered

```mach
pub rec Gathered {
    marks: [KINDS]std.collections.vector.Vector[bool];
    lists: [KINDS]std.collections.vector.Vector[u32];
    fresh: bool;
}
```

the names a printing of part of a module wrote, so the rest of the part writes what they name and nothing else: per
kind a mark per id and the ids in the order they were marked, so the marks made since a count can be given back

| Field | Type | |
| :--- | :--- | :--- |
| `marks` | `[KINDS]std.collections.vector.Vector[bool]` | per kind, whether each id was named |
| `lists` | `[KINDS]std.collections.vector.Vector[u32]` | per kind, the ids named, in order |
| `fresh` | `bool` | a name was marked that was not before |

## Functions

### describe

```mach
pub fun describe(e: Error) str
```

what refused the text, as a reader of the failure is told it

### init

```mach
pub fun init(w: *std.io.writer.Writer, m: *Module) Printer
```

a printer of m to w, its names not yet given

### dnit

```mach
pub fun dnit(p: *Printer)
```

give back the printer's storage

### gathered_init

```mach
pub fun gathered_init(a: *std.allocator.Allocator) Gathered
```

nothing gathered, storage from a

### gathered_dnit

```mach
pub fun gathered_dnit(g: *Gathered)
```

give back what was gathered

### gathered

```mach
pub fun gathered(g: *Gathered, kind: usize, id: u32) bool
```

whether id `id` of `kind` was named

### gathered_back

```mach
pub fun gathered_back(g: *Gathered, kind: usize, count: usize)
```

give back every mark of `kind` past the first `count` its list holds

### gathered_sort

```mach
pub fun gathered_sort(g: *Gathered)
```

put the types and the debug table's entries gathered in the order of their ids, which is the order they are written in

### statements

```mach
pub fun statements(p: *Printer, kind: usize, count: usize) usize
```

how many statements of `kind` are written, of `count` the module holds: every one, but where the printer gathers those
named so far, which writing one may add to

### statement

```mach
pub fun statement(p: *Printer, kind: usize, i: usize) u32
```

the id of statement `i` of those of `kind` written

### prepare

```mach
pub fun prepare(p: *Printer)
```

give the module's types and members their names and keep its symbol names,
before anything is written

### named

```mach
pub fun named(p: *Printer, t: Type) bool
```

whether a type is a structure or union, which prints by its name

### member_name

```mach
pub fun member_name(p: *Printer, t: Type, member: u32) opt[View]
```

the name a member of a structure or union prints by

### header

```mach
pub fun header(p: *Printer)
```

write the version, the target and the language statements, which every text
begins with, the language when the module states one

### ok

```mach
pub fun ok(p: *Printer) bool
```

whether every write so far has succeeded

### fail

```mach
pub fun fail(p: *Printer, e: Error)
```

keep the first failure

### from_ir

```mach
pub fun from_ir[T](p: *Printer, r: res[T, mirl.ir.module.Error]) opt[T]
```

a read of the module, or none after keeping its refusal

### from_types

```mach
pub fun from_types[T](p: *Printer, r: res[T, mirl.ir.type.table.Error]) opt[T]
```

a read of the type table, or none after keeping its refusal

### from_debug

```mach
pub fun from_debug[T](p: *Printer, r: res[T, mirl.ir.debug.table.Error]) opt[T]
```

a read of the debug table, or none after keeping its refusal

### bytes

```mach
pub fun bytes(p: *Printer, v: View)
```

write bytes as they are

### text

```mach
pub fun text(p: *Printer, s: str)
```

write a string of the source as it is

### byte

```mach
pub fun byte(p: *Printer, c: u8)
```

write one byte

### newline

```mach
pub fun newline(p: *Printer)
```

end the line, after the trailing comments of the anchor it belongs to

### anchor

```mach
pub fun anchor(p: *Printer, a: Anchor, indent: str)
```

write the comments of an anchor that stand on lines of their own, each at
the indent, and take the anchor as the one whose trailing comments end the
next line, nothing when the printing has no notes

### noted

```mach
pub fun noted(p: *Printer, a: Anchor) bool
```

whether an anchor has comments of its own, which a statement written on one
line then spreads over its lines to stand beside

### number

```mach
pub fun number(p: *Printer, n: u64)
```

write a number in decimal

### wide

```mach
pub fun wide(p: *Printer, words: Slice[u64])
```

write a number of any width, its words low first, in hex

### path

```mach
pub fun path(v: View) bool
```

whether a name is a path: idents joined by single dots

### string

```mach
pub fun string(p: *Printer, v: View)
```

write a quoted string, escaping what the grammar escapes

### convention

```mach
pub fun convention(p: *Printer, k: mirl.ir.type.calling.Calling)
```

write the convention a signature names, by its row's spelling

### name

```mach
pub fun name(p: *Printer, v: View)
```

write a name, bare when it is a path and quoted otherwise

### word

```mach
pub fun word(p: *Printer, s: str)
```

write a name held as a string of the source, such as a row's

### entry

```mach
pub fun entry(p: *Printer, kind: u8, index: u32)
```

write a debug entry's name, its kind's letter and its position

### stated_ref

```mach
pub fun stated_ref(p: *Printer, d: Stated)
```

write the label of a declaration a call states its callee keeps

| Parameter | |
| :--- | :--- |
| `p` | the printer |
| `d` | the declaration, gathered when the printer writes a part |

### file_ref

```mach
pub fun file_ref(p: *Printer, f: mirl.ir.debug.record.File)
```

write the name of a source file

### location_ref

```mach
pub fun location_ref(p: *Printer, l: mirl.ir.debug.record.Location)
```

write the name of a source location

### scope_ref

```mach
pub fun scope_ref(p: *Printer, s: mirl.ir.debug.record.Scope)
```

write the name of a debug scope

### dtype_ref

```mach
pub fun dtype_ref(p: *Printer, t: mirl.ir.debug.record.Type)
```

write the name of a debug type

### routine_ref

```mach
pub fun routine_ref(p: *Printer, f: mirl.ir.debug.record.Routine)
```

write the name of a function's description

### variable_ref

```mach
pub fun variable_ref(p: *Printer, b: mirl.ir.debug.record.Binding)
```

write the name of a variable binding

### symbol

```mach
pub fun symbol(p: *Printer, s: Symbol)
```

write the name of a function or global

### results

```mach
pub fun results(p: *Printer, f: mirl.ir.type.table.Function)
```

write a signature's results: nothing for none, one bare, several in parentheses

### variadic

```mach
pub fun variadic(p: *Printer, f: mirl.ir.type.table.Function)
```

write the `...` that ends a variadic signature's parameters, after a comma
where it has any

### parameter

```mach
pub fun parameter(p: *Printer, f: mirl.ir.type.table.Function, i: usize)
```

write a parameter of a signature: its type and its extension

### ty

```mach
pub fun ty(p: *Printer, t: Type)
```

write the name of a type

### plain_pointer

```mach
pub fun plain_pointer(p: *Printer, t: Type) bool
```

whether a type is `ptr`, the pointer of address space 0, which an address
literal has when nothing states another

### constant_type

```mach
pub fun constant_type(p: *Printer, c: Constant) opt[Type]
```

the type a constant has

### literal

```mach
pub fun literal(p: *Printer, c: Constant, implied: opt[Type])
```

write a constant as a literal, stating its type with `::`, or before its
braces for an aggregate or its string for a run of bytes, unless its place
gives it that type

| Parameter | |
| :--- | :--- |
| `p` | the printer |
| `c` | the constant |
| `implied` | the type the place it stands in gives it, none where it gives none |

### typedefs

```mach
pub fun typedefs(p: *Printer)
```

write every typedef: each structure or union, its members and their offsets. where the printer gathers, those of the
types gathered

### apart

```mach
pub fun apart(p: *Printer)
```

start a block of lines that stands apart, a blank line before it unless one
was just written

### decorated

```mach
pub fun decorated(p: *Printer, indent: str)
```

close a decorator and put what it marks on the next line at the indent, so
each decorator stands on a line of its own directly above what it marks. the
line ends without the anchor's trailing comments, which end the line of what
the decorator marks

### decorator

```mach
pub fun decorator(p: *Printer, s: str, indent: str)
```

write a decorator whole, its text from its path through its arguments, on a
line of its own

### closed

```mach
pub fun closed(p: *Printer, indent: str)
```

close a decorator's arguments and the decorator

### written

```mach
pub fun written(p: *Printer)
```

note a line written that is not blank

