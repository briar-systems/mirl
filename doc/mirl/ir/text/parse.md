[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **parse**

# mirl.ir.text.parse

reading the text form of a module

a text is read in passes over saved positions. the first reads each
statement and declares what it names: typedefs, the debug table, then
globals and functions without their initial values or bodies, so every
symbol exists before one is named. the next reads the initial values, and
the last builds the function bodies.

Source: [`src/ir/text/parse.mach`](../../../../src/ir/text/parse.mach)

Uses types from [`mirl.ir.module`](../module.md), [`mirl.ir.text.parse.refusal`](parse/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Header`](#header) | `rec` | the target and language statements of a text |
| [`Stated`](#stated) | `rec` | a language statement: its name, a view of the text, and its code |
| [`Into`](#into) | `tag` | how a text read into a module that already holds others meets the module's names |

| Functions | |
| :--- | :--- |
| [`header`](#header-1) | read the header: the version statement, which must be this library's when the text has one, the target statement, and the language statement when the text states one |
| [`parse_into`](#parse_into) | read the items of a text into a module that already holds others |
| [`parse`](#parse) | read the text of a module |
| [`parse_body`](#parse_body) | read the text of a module that has no version statement, the entry point of the IR text files under test/ir |
| [`parse_noted`](#parse_noted) | read the text of a module and keep its comments, which `print_noted` writes back beside what they were written beside |

---

## Types

### Header

```mach
pub rec Header {
    at:       Token;
    tuple:    mirl.ir.module.Tuple;
    ext:      std.collections.vector.Vector[View];
    language: opt[Stated];
}
```

the target and language statements of a text

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Token` | its target's first part, where a refusal of the target points |
| `tuple` | `mirl.ir.module.Tuple` | the parts, each a view of the text as its owner spells it |
| `language` | `opt[Stated]` | the source language the text states, or none |

### Stated

```mach
pub rec Stated {
    name:  View;
    dwarf: u16;
}
```

a language statement: its name, a view of the text, and its code

### Into

```mach
pub tag Into: u8 {
    define;
    bind;
}
```

how a text read into a module that already holds others meets the module's names

| Case | Payload | |
| :--- | :--- | :--- |
| `define` |  | every name the text states is new to the module, and a name the module holds is refused, as a legalisation delivers a function written in the text form |
| `bind` |  | a name the module holds is the symbol the text states: an `ext` statement binds to the module's function of the same signature or to its global of the same name, which keeps the module's type, and a function with a body binds its body to the module's declaration of that signature, as an available copy of another module's definition (`FunctionData.available`), taking the text's inlining where the declaration states none and the extensions the text names in place of the declaration's, since how and where a body may be expanded is the body's. a new name is declared as the text states it, and a body under it is available too, a shared definition's (`mirl.ir.linkage.Linkage.shared`) with them. a copy of a merged definition (`mirl.ir.linkage.copied`) is the module's own instead, since every object naming it holds one: a new name is defined as the text states it, and a name the module defines as a merged definition of the same signature keeps the module's body, which every copy stands for. a typedef of a type the module names already is that type under the module's names, and a debug type of a key the module's debug table holds already is that entry. a global's definition is refused, as no available copy defines one |

## Functions

### header

```mach
pub fun header(p: *Parser, versioned: bool) Header
```

read the header: the version statement, which must be this library's when
the text has one, the target statement, and the language statement when the
text states one

### parse_into

```mach
pub fun parse_into(m: *Module, a: *std.allocator.Allocator, text: View, into: Into) err[mirl.ir.text.parse.refusal.Error]
```

read the items of a text into a module that already holds others

the text has no version or target statement. its names are resolved among the
module's symbols and its own, as `into` says. the directory its debug table
states is the text's own: the module keeps its directory, and where the two
differ each relative file path the text states is joined to the text's
directory, so it names the file the text meant. a refusal leaves what was read
before it in the module, so the caller gives the module up, as the pass driver
does when a pass refuses.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `a` | the allocator the reading takes its scratch storage from |
| `text` | the items |
| `into` | how the text's names meet the module's |
| **returns** | ok, or the first line refused |

### parse

```mach
pub fun parse(a: *std.allocator.Allocator, text: View) res[Module, mirl.ir.text.parse.refusal.Error]
```

read the text of a module

| Parameter | |
| :--- | :--- |
| `a` | the allocator the module takes its storage from |
| `text` | the text, which a refusal's names are views of |
| **returns** | the module, which the caller releases, or the first line refused |

### parse_body

```mach
pub fun parse_body(a: *std.allocator.Allocator, text: View) res[Module, mirl.ir.text.parse.refusal.Error]
```

read the text of a module that has no version statement, the entry point of
the IR text files under test/ir

the text starts with its target statement, and one that starts with a
version statement is refused. the text is read as it is, so a file stays valid across releases.

| Parameter | |
| :--- | :--- |
| `a` | the allocator the module takes its storage from |
| `text` | the text, which a refusal's names are views of |
| **returns** | the module, which the caller releases, or the first line refused |

### parse_noted

```mach
pub fun parse_noted(a: *std.allocator.Allocator, text: View, kept: *Notes) res[Module, mirl.ir.text.parse.refusal.Error]
```

read the text of a module and keep its comments, which `print_noted` writes
back beside what they were written beside

| Parameter | |
| :--- | :--- |
| `a` | the allocator the module takes its storage from |
| `text` | the text, which a refusal's names and the notes' comments are views of |
| `kept` | the notes the comments are given to, which the caller made and releases |
| **returns** | the module, which the caller releases, or the first line refused |

