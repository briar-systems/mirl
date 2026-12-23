[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **assembly**

# mirl.target.wasm.assembly

an inline assembly block's wasm form

masc's inline reader takes a set of registers, so a typed stream's block is
read here: its text is wasm's plain instructions, read and encoded by masc's
body reader (`masc.isa.wasm.body`) under the build's context and observed by
its stream, after each `{name}` the block declares is spelled as what it
stands for. a name of a register or of memory stands for the index of a
local that holds the value it binds, for memory the address, as a block
reaches memory through a load or a store of its own, and a name of an
immediate stands for its value. any other braced text is left for the reader
to refuse, as wasm's text has no braces.

masc states no footprint of such a block, so what the block may do is read
here, off the encoded rows: it names no local but its names', nothing of the
module's index spaces, whose numbers only a link settles, branches to no
block it did not open and does not return, as that would skip the frame's
unwind. it reads and writes memory only as it declares. a block of plain
instructions is held to the stack it found, taking nothing off it and leaving
nothing on it. one that opens blocks or jumps has heights only a validator
reads across its labels, so its code is written inside a block of its own
(`Read.fenced`), which holds it to the same stack where the module loads.
neither reads the value types of what it moves, which the module's validation
holds.

Source: [`src/target/wasm/assembly.mach`](../../../../src/target/wasm/assembly.mach)

Uses types from [`mirl.target.wasm.writer`](writer.md).

| Type | | |
| :--- | :--- | :--- |
| [`Bind`](#bind) | `rec` | what one `{name}` of a block stands for |
| [`Read`](#read) | `rec` | a block read |
| [`Error`](#error) | `tag` | why a block was not read |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back what a block read holds |
| [`read`](#read-1) | block `text` read in wasm's text under `ctx`, whose stream observes it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CLASS` | `str` | `"a register class, which wasm has none of but class 0, a local of the value's own type"` | what a block of wasm text is refused for, as the refusal words it |
| `IMMEDIATE` | `str` | `"an immediate that is not an integer constant, as no number stands for a symbol in wasm's text"` |  |
| `LOCAL` | `str` | `` "a local no `{name}` of the block binds" `` |  |
| `MODULE` | `str` | `"an index of the module's, which only a link settles"` |  |
| `LABEL` | `str` | `"a branch to a block the block did not open"` |  |
| `RETURN` | `str` | `"a return, which would skip the function's unwind"` |  |
| `OPEN` | `str` | `"a block the block does not close"` |  |
| `READS` | `str` | `"a read of memory the block does not declare"` |  |
| `WRITES` | `str` | `"a write of memory the block does not declare"` |  |
| `SHORT` | `str` | `"an instruction that takes more off the stack than the block put on it"` |  |
| `LEFT` | `str` | `"a stack that is not as the block found it where the block ends"` |  |
| `UNREAD` | `str` | `"code the block's own encoding does not decode to"` |  |

## Types

### Bind

```mach
pub rec Bind {
    name:   View;
    number: i64;
    local:  bool;
}
```

what one `{name}` of a block stands for

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | how the text names it |
| `number` | `i64` | the value it is spelled as |
| `local` | `bool` | it stands for a local, which the block may name |

### Read

```mach
pub rec Read {
    code:   std.collections.vector.Vector[u8];
    starts: std.collections.vector.Vector[usize];
    fenced: bool;
}
```

a block read

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `std.collections.vector.Vector[u8]` | its encoded instructions, given back with `dnit` |
| `starts` | `std.collections.vector.Vector[usize]` | where in `code` each instruction starts |
| `fenced` | `bool` | its code must stand inside a block of its own |

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    text:    str;
    refused: str;
}
```

why a block was not read

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `text` | `str` | masc's words for the text it did not read |
| `refused` | `str` | what the block does that a block may not |

## Functions

### dnit

```mach
pub fun dnit(r: *Read)
```

give back what a block read holds

### read

```mach
pub fun read(a: *std.allocator.Allocator, codec: *masc.core.dispatch.Codec, ctx: *masc.core.state.Context, text: View, binds: Slice[Bind], reads: bool, writes: bool, features: *mirl.target.wasm.writer.Features) res[Read, Error]
```

block `text` read in wasm's text under `ctx`, whose stream observes it

| Parameter | |
| :--- | :--- |
| `a` | the allocator |
| `codec` | the set's codec |
| `ctx` | the build's context |
| `text` | the block's text |
| `binds` | what each of its names stands for |
| `reads` | it may read memory |
| `writes` | it may write memory |
| `features` | the module's features, which each instruction read notes |
| **returns** | its code, owned by the caller and given back with `dnit`, or why it may not stand |

