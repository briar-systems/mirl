[mirl](../../README.md) / [cli](../README.md) / [cmd](README.md) / **verify**

# mirl.cli.cmd.verify

`mirl verify <file>`: parse the text and check the module against the verifier

a module is checked as one open to every pass, or with `--legal` as one
past legalisation, whose functions' region trees the structure analysis
reads, so the structured rule holds a target that requires structured
control to it

Source: [`src/cli/cmd/verify.mach`](../../../../src/cli/cmd/verify.mach)

Uses types from [`mirl.cli.command`](../command.md), [`mirl.ir.module`](../../ir/module.md).

| Functions | |
| :--- | :--- |
| [`read`](#read) | verify a module read from text once against the target it is compiled for, with no build open, before a command hands it to a compilation, which verifies nothing it is given unless it is checked, as the stage `verify` |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LEGAL` | `std.args.Flag` | `args.Flag{...}` | the flag that checks a module as past legalisation |
| `SPEC` | `std.args.Command` | `args.Command{...}` | the command's registration |
| `COMMAND` | `mirl.cli.command.Command` | `command.Command{...}` | the command as the program runs it |

## Functions

### read

```mach
pub fun read(call: *mirl.cli.command.Call, m: *mirl.ir.module.Module, t: *Target) i64
```

verify a module read from text once against the target it is compiled for,
with no build open, before a command hands it to a compilation, which
verifies nothing it is given unless it is checked, as the stage `verify`

| Parameter | |
| :--- | :--- |
| `call` | the command's context, whose operand names the text's file |
| `m` | the module the text reads as |
| `t` | the target the command compiles it for |
| **returns** | exit.OK, or the exit code of the refusal |

