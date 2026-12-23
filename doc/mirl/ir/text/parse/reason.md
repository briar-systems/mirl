[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **reason**

# mirl.ir.text.parse.reason

why the parser refused a text, the level below the refusal that says where

Source: [`src/ir/text/parse/reason.mach`](../../../../../src/ir/text/parse/reason.mach)

Uses types from [`mirl.build.failure`](../../../build/failure.md), [`mirl.ir.debug.table`](../../debug/table.md), [`mirl.ir.module`](../../module.md), [`mirl.ir.type.table`](../../type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Named`](#named) | `rec` | a name and what kind of thing it names |
| [`Error`](#error) | `tag` | why a text was refused |

| Functions | |
| :--- | :--- |
| [`describe`](#describe) | write why a text was refused, as the reason alone |

---

## Types

### Named

```mach
pub rec Named {
    what: str;
    name: View;
}
```

a name and what kind of thing it names

| Field | Type | |
| :--- | :--- | :--- |
| `what` | `str` | the kind of thing, such as `value` or `block` |
| `name` | `View` | the name as the text spells it, a view of the text |

### Error

```mach
pub tag Error: u8 {
    expected:   str;
    unexpected: str;
    large;
    unversioned;
    version:     View;
    unknown:     Named;
    unresolved:  Named;
    duplicate:   Named;
    rebound:     Named;
    unsupported: str;
    results:     u32;
    build:       mirl.build.failure.Error;
    ir:          mirl.ir.module.Error;
    types:       mirl.ir.type.table.Error;
    debug:       mirl.ir.debug.table.Error;
    alloc:       std.allocator.Error;
    form;
}
```

why a text was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `expected` | `str` | the text has something else where this should be |
| `unexpected` | `str` | a byte or token the grammar has no place for, and why |
| `large` |  | a number too large for where it stands |
| `unversioned` |  | the text does not start with the version statement it must start with |
| `version` | `View` | the text was written by this version of mirl, not ours, as the text spells it with its quotes: a view of the text |
| `unknown` | `Named` | a name no row or table knows |
| `unresolved` | `Named` | a name nothing defines, or that is only defined by what needs it |
| `duplicate` | `Named` | a name defined twice in the scope it is defined in |
| `rebound` | `Named` | a function a bound text states under another signature than the module's function of that name |
| `unsupported` | `str` | a construct the text form reserves and this reader does not read |
| `results` | `u32` | an instruction that gives this many results, not as many as the statement names |
| `build` | `mirl.build.failure.Error` | the builder refused an instruction, block or global |
| `ir` | `mirl.ir.module.Error` | the module refused an item |
| `types` | `mirl.ir.type.table.Error` | the type table refused a type |
| `debug` | `mirl.ir.debug.table.Error` | the debug table refused an entry |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `form` |  | a form read through this parser refused in its own terms, which that form's reading keeps |

## Functions

### describe

```mach
pub fun describe(w: *std.io.writer.Writer, why: Error) err[WriteError]
```

write why a text was refused, as the reason alone

