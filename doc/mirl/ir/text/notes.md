[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **notes**

# mirl.ir.text.notes

the comments of a text, kept beside the module it reads into

a comment is no part of the module. a reader that is asked to keep them
marks where each statement it reads starts and what the statement made, an
anchor, and the comments are then given to the anchors: a comment on a line
of its own to the first statement after it, and one after code on its line
to the statement that line belongs to. the printer writes each before or
after its anchor, so a comment moves with what it was written beside, and a
printing without notes writes none.

Source: [`src/ir/text/notes.mach`](../../../../src/ir/text/notes.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `def` |  |
| [`Anchor`](#anchor) | `rec` | what a comment stands beside: a kind and the ids that name the item, such as a function and an instruction of it |
| [`Mark`](#mark) | `rec` | where a statement that made an anchor starts |
| [`Note`](#note) | `rec` | one comment given to an anchor |
| [`Notes`](#notes) | `rec` | the comments of one text |

| Functions | |
| :--- | :--- |
| [`at`](#at) | an anchor of a kind and its ids |
| [`init`](#init) | no notes yet |
| [`dnit`](#dnit) | give back the lists |
| [`mark`](#mark-1) | note that a statement starting on a line made an anchor |
| [`gather`](#gather) | read the comments of a text and give each to its anchor, once the reader has marked every statement of it |
| [`of`](#of) | the comments given to an anchor, in the order the text wrote them |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `VERSION` | `Kind` | `0` |  |
| `TARGET` | `Kind` | `1` |  |
| `LANGUAGE` | `Kind` | `2` |  |
| `TYPEDEF` | `Kind` | `3` |  |
| `MEMBER` | `Kind` | `4` |  |
| `TYPEDEF_END` | `Kind` | `5` |  |
| `DEBUG` | `Kind` | `6` |  |
| `ENTRY` | `Kind` | `7` |  |
| `DEBUG_END` | `Kind` | `8` |  |
| `GLOBAL` | `Kind` | `9` |  |
| `FUNCTION` | `Kind` | `10` |  |
| `BLOCK` | `Kind` | `11` |  |
| `INSTRUCTION` | `Kind` | `12` |  |
| `RECORD` | `Kind` | `13` |  |
| `FUNCTION_END` | `Kind` | `14` |  |
| `END` | `Kind` | `15` |  |
| `STATED` | `Kind` | `16` |  |
| `FILE` | `u32` | `0` | the debug statements an ENTRY anchor's first part names, the directory's second part zero |
| `LOCATION` | `u32` | `1` |  |
| `TYPE` | `u32` | `2` |  |
| `ROUTINE` | `u32` | `3` |  |
| `SCOPE` | `u32` | `4` |  |
| `VARIABLE` | `u32` | `5` |  |
| `DIRECTORY` | `u32` | `6` |  |

## Types

### Kind

```mach
pub def Kind: u8
```

### Anchor

```mach
pub rec Anchor {
    kind: Kind;
    a:    u32;
    b:    u32;
}
```

what a comment stands beside: a kind and the ids that name the item, such as
a function and an instruction of it

### Mark

```mach
pub rec Mark {
    line:   u32;
    seq:    u32;
    anchor: Anchor;
}
```

where a statement that made an anchor starts

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `u32` | its first line |
| `seq` | `u32` | its place among the marks, which orders marks of one line |
| `anchor` | `Anchor` | what it made |

### Note

```mach
pub rec Note {
    anchor:   Anchor;
    trailing: bool;
    text:     View;
    seq:      u32;
}
```

one comment given to an anchor

| Field | Type | |
| :--- | :--- | :--- |
| `anchor` | `Anchor` | what it stands beside |
| `trailing` | `bool` | it follows code on its line, so it is written after its anchor |
| `text` | `View` | its bytes from `#`, a view of the text it was read from |
| `seq` | `u32` | its place in the text, which orders comments of one anchor |

### Notes

```mach
pub rec Notes {
    a:     *std.allocator.Allocator;
    marks: std.collections.vector.Vector[Mark];
    list:  std.collections.vector.Vector[Note];
}
```

the comments of one text

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator the lists take |
| `marks` | `std.collections.vector.Vector[Mark]` | where each statement starts, which the reader adds |
| `list` | `std.collections.vector.Vector[Note]` | the comments, sorted by anchor once given |

## Functions

### at

```mach
pub fun at(kind: Kind, a: u32, b: u32) Anchor
```

an anchor of a kind and its ids

### init

```mach
pub fun init(a: *std.allocator.Allocator) Notes
```

no notes yet

### dnit

```mach
pub fun dnit(n: *Notes) err[std.allocator.Error]
```

give back the lists

### mark

```mach
pub fun mark(n: *Notes, line: u32, anchor: Anchor) err[std.allocator.Error]
```

note that a statement starting on a line made an anchor

### gather

```mach
pub fun gather(n: *Notes, text: View) err[std.allocator.Error]
```

read the comments of a text and give each to its anchor, once the reader
has marked every statement of it

| Parameter | |
| :--- | :--- |
| `n` | the notes |
| `text` | the text the reader read, which the notes' views are of |
| **returns** | ok, or the allocator's refusal |

### of

```mach
pub fun of(n: *Notes, anchor: Anchor) Slice[Note]
```

the comments given to an anchor, in the order the text wrote them

