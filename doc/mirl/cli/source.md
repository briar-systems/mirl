[mirl](../README.md) / [cli](README.md) / **source**

# mirl.cli.source

the text of the file a command's operand names, and its parse as a module

Source: [`src/cli/source.mach`](../../../src/cli/source.mach)

Uses types from [`mirl.cli.command`](command.md), [`mirl.ir.module`](../ir/module.md).

| Functions | |
| :--- | :--- |
| [`text`](#text) | the text of the operand file, every byte of it, a NUL included |
| [`load`](#load) | the module the operand file reads as, read and parsed as the stage `load`, whose log line counts its functions with a body |
| [`load_noted`](#load_noted) | the module the operand file reads as, as `load`, keeping its comments in kept and its text in read where each is not nil |
| [`parse_noted`](#parse_noted) | the module a text reads as, its version statement first |

---

## Functions

### text

```mach
pub fun text(call: *mirl.cli.command.Call) res[View, i64]
```

the text of the operand file, every byte of it, a NUL included

| Parameter | |
| :--- | :--- |
| `call` | the command's context, whose operand is the path |
| **returns** | the text, held by the context's allocator, or the exit code of the refusal or failure to read it |

### load

```mach
pub fun load(call: *mirl.cli.command.Call) res[mirl.ir.module.Module, i64]
```

the module the operand file reads as, read and parsed as the stage `load`, whose log line
counts its functions with a body

| Parameter | |
| :--- | :--- |
| `call` | the command's context, whose operand is the path |
| **returns** | the module, which the caller releases, or the exit code of the refusal |

### load_noted

```mach
pub fun load_noted(call: *mirl.cli.command.Call, kept: *Notes, read: *View) res[mirl.ir.module.Module, i64]
```

the module the operand file reads as, as `load`, keeping its comments in kept and its text in
read where each is not nil

### parse_noted

```mach
pub fun parse_noted(call: *mirl.cli.command.Call, text: View, kept: *Notes) res[mirl.ir.module.Module, i64]
```

the module a text reads as, its version statement first

| Parameter | |
| :--- | :--- |
| `call` | the command's context, whose operand names the text's file |
| `text` | the text |
| `kept` | where the text's comments are kept, nil to drop them |
| **returns** | the module, which the caller releases, or the exit code of the refusal |

