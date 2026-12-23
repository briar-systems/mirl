[mirl](../../README.md) / [cli](../README.md) / [cmd](README.md) / **fmt**

# mirl.cli.cmd.fmt

`mirl fmt <file>`: parse the text and print the module in its canonical
form, with its comments beside what they were written beside

Source: [`src/cli/cmd/fmt.mach`](../../../../src/cli/cmd/fmt.mach)

Uses types from [`mirl.cli.command`](../command.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WRITE` | `std.args.Flag` | `args.Flag{...}` | the flag that rewrites the file in place instead of printing it |
| `SPEC` | `std.args.Command` | `args.Command{...}` | the command's registration |
| `COMMAND` | `mirl.cli.command.Command` | `command.Command{...}` | the command as the program runs it |

