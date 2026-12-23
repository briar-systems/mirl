[mirl](../README.md) / [ir](README.md) / **wording**

# mirl.ir.wording

the words for why the module, a builder or the opcode table's checker refused something, which the text parser and
the failure reporter both say. each writes a phrase with no lead and no newline

Source: [`src/ir/wording.mach`](../../../src/ir/wording.mach)

Uses types from [`mirl.build.error`](../build/error.md), [`mirl.ir.module`](module.md).

| Functions | |
| :--- | :--- |
| [`module_error`](#module_error) | write why the module or a body refused an edit or a read |
| [`build_error`](#build_error) | write why a builder refused a call |

---

## Functions

### module_error

```mach
pub fun module_error(w: *std.io.writer.Writer, m: *Module, row: *Row, e: mirl.ir.module.Error) err[WriteError]
```

write why the module or a body refused an edit or a read

| Parameter | |
| :--- | :--- |
| `w` | the writer the phrase goes to |
| `m` | the module refusing, nil when it is released |
| `row` | the row of the instruction refused, nil for none |
| `e` | the refusal |
| **returns** | ok, or the writer's refusal |

### build_error

```mach
pub fun build_error(w: *std.io.writer.Writer, m: *Module, row: *Row, e: mirl.build.error.Error) err[WriteError]
```

write why a builder refused a call

| Parameter | |
| :--- | :--- |
| `w` | the writer the phrase goes to |
| `m` | the module built, nil when it is released |
| `row` | the row of the instruction refused, nil for none |
| `e` | the refusal |
| **returns** | ok, or the writer's refusal |

