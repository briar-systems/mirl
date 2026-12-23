[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **debug**

# mirl.ir.text.parse.debug

reading the debug table

the table is one `debug` block: the directory its files resolve against,
where it states one, then statements each naming an entry. a debug type may
name a type declared after it, so each type is declared when its statement is
read, and its members are read once the block is.

Source: [`src/ir/text/parse/debug.mach`](../../../../../src/ir/text/parse/debug.mach)

Uses types from [`mirl.ir.debug.record`](../../debug/record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Pending`](#pending) | `rec` | a declared debug type whose members are still to be read |

| Functions | |
| :--- | :--- |
| [`ref`](#ref) | read the name of an entry of a scope |
| [`table`](#table) | read the debug block, from its `debug` word, then the members of every type it declared |

---

## Types

### Pending

```mach
pub rec Pending {
    at:     Mark;
    type:   mirl.ir.debug.record.Type;
    kind:   u8;
    line:   u32;
    column: u32;
}
```

a declared debug type whose members are still to be read

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Mark` | where they start |
| `type` | `mirl.ir.debug.record.Type` | the type |
| `kind` | `u8` | which shape they are |
| `line` | `u32` | where the entry starts |
| `column` | `u32` | where the entry starts |

## Functions

### ref

```mach
pub fun ref(p: *Parser, s: *Scope, what: str) u32
```

read the name of an entry of a scope

### table

```mach
pub fun table(p: *Parser)
```

read the debug block, from its `debug` word, then the members of every type
it declared

