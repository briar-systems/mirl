[mirl](../../README.md) / [ir](../README.md) / [text](README.md) / **debug**

# mirl.ir.text.debug

printing the debug table: files, locations, debug types, functions, scopes and variables

the table prints as one `debug` block: the directory its files resolve
against first, where it states one, then each entry a statement naming it by
its kind's letter and position, every file first and then every location,
type, function, scope and variable, so each names only entries before it but
for a type, which may name any other.

Source: [`src/ir/text/debug.mach`](../../../../src/ir/text/debug.mach)

| Functions | |
| :--- | :--- |
| [`table`](#table) | write the module's debug table, its directory and every entry, nothing when it has neither |

---

## Functions

### table

```mach
pub fun table(p: *Printer)
```

write the module's debug table, its directory and every entry, nothing when it has neither. where the printer
gathers, the directory and the entries gathered, nothing when it gathered no entry

