[mirl](../README.md) / [failure](README.md) / **text**

# mirl.failure.text

the shape of mirl's diagnostics: a headline, the place it points at, and tagged lines under it

Source: [`src/failure/text.mach`](../../../src/failure/text.mach)

Uses types from [`mirl.ir.debug.record`](../ir/debug/record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Out`](#out) | `rec` | where a failure is worded |

| Functions | |
| :--- | :--- |
| [`lead`](#lead) | the lead of a headline, the out's head and a space, nothing when it has none |
| [`headline`](#headline) | a headline with its message as one string |
| [`at`](#at) | the place a diagnostic points at, `@ path:line:column` |
| [`source`](#source) | the source place the instruction a refusal names was built for, `@ path:line:column`, the column left out when it states none |
| [`in_file`](#in_file) | the file a diagnostic points at, when no line within it is named |
| [`tagged`](#tagged) | a tagged line under a diagnostic, `tag text` |
| [`view`](#view) | a view of the text written as it is |
| [`named`](#named) | an error that names what it failed on, `error message 'name'` |
| [`named_because`](#named_because) | an error that names what it failed on and why, `error message 'name' (cause)` |
| [`headline_because`](#headline_because) | a headline and why, `error message (cause)` |
| [`rule`](#rule) | a verifier refusal, `error[verify.rule] message` |
| [`symbol`](#symbol) | the symbol a refusal is in, `in @name`, when it names one |
| [`op`](#op) | the target op a refusal names, `op "set" "op"`, when it names one |
| [`form`](#form) | the ir form a refusal names in place of a target op, `use form`, when it names one |
| [`extension`](#extension) | the extension a refusal names, `extension name`, when it names one |
| [`failure`](#failure) | a failure of mink's under a diagnostic, as a note in mink's own words |
| [`refusal`](#refusal) | a refusal mink's catalog or masc wrote, in their words under the out's head, with the place and the choices they name |
| [`tool`](#tool) | where the failures a tool reports to the writer `w` go, each headline led by `error` |

---

## Types

### Out

```mach
pub rec Out {
    a:    *std.allocator.Allocator;
    w:    *std.io.writer.Writer;
    file: str;
    head: str;
}
```

where a failure is worded

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator a wording takes its scratch storage from |
| `w` | `*std.io.writer.Writer` | the writer the words go to |
| `file` | `str` | the file the module was read from, nil when it was read from none |
| `head` | `str` | the word every headline leads with, as `error`, nil for none when the reader frames each failure itself |

## Functions

### lead

```mach
pub fun lead(o: *Out)
```

the lead of a headline, the out's head and a space, nothing when it has none

| Parameter | |
| :--- | :--- |
| `o` | where the diagnostic goes |

### headline

```mach
pub fun headline(o: *Out, message: str)
```

a headline with its message as one string

### at

```mach
pub fun at(o: *Out, path: str, line: u64, column: u64)
```

the place a diagnostic points at, `@ path:line:column`

### source

```mach
pub fun source(o: *Out, m: *Module, l: opt[mirl.ir.debug.record.Location])
```

the source place the instruction a refusal names was built for,
`@ path:line:column`, the column left out when it states none. nothing
when it states no place

### in_file

```mach
pub fun in_file(o: *Out, path: str)
```

the file a diagnostic points at, when no line within it is named

### tagged

```mach
pub fun tagged(o: *Out, tag: str, text: str)
```

a tagged line under a diagnostic, `tag text`

### view

```mach
pub fun view(o: *Out, v: View)
```

a view of the text written as it is

### named

```mach
pub fun named(o: *Out, message: str, name: str)
```

an error that names what it failed on, `error message 'name'`

### named_because

```mach
pub fun named_because(o: *Out, message: str, name: str, cause: str)
```

an error that names what it failed on and why, `error message 'name' (cause)`

### headline_because

```mach
pub fun headline_because(o: *Out, message: str, cause: str)
```

a headline and why, `error message (cause)`

### rule

```mach
pub fun rule(o: *Out, name: str, message: str)
```

a verifier refusal, `error[verify.rule] message`

### symbol

```mach
pub fun symbol(o: *Out, name: View)
```

the symbol a refusal is in, `in @name`, when it names one

### op

```mach
pub fun op(o: *Out, set: View, name: View)
```

the target op a refusal names, `op "set" "op"`, when it names one

### form

```mach
pub fun form(o: *Out, name: View)
```

the ir form a refusal names in place of a target op, `use form`, when it names one

### extension

```mach
pub fun extension(o: *Out, name: View)
```

the extension a refusal names, `extension name`, when it names one

### failure

```mach
pub fun failure(o: *Out, a: *std.allocator.Allocator, f: Fail)
```

a failure of mink's under a diagnostic, as a note in mink's own words

### refusal

```mach
pub fun refusal(o: *Out, f: Fail) bool
```

a refusal mink's catalog or masc wrote, in their words under the out's head, with the place and the
choices they name

| Parameter | |
| :--- | :--- |
| `o` | where the diagnostic goes |
| `f` | the refusal |
| **returns** | whether it was written, false where the allocator refused the words their storage |

### tool

```mach
pub fun tool(a: *std.allocator.Allocator, w: *std.io.writer.Writer, file: str) Out
```

where the failures a tool reports to the writer `w` go, each headline led by `error`

| Parameter | |
| :--- | :--- |
| `a` | the allocator a wording takes its scratch storage from |
| `w` | the writer |
| `file` | the file the module was read from, nil for none |
| **returns** | the place the tool's failures are worded into |

