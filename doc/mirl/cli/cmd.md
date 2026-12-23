[mirl](../README.md) / [cli](README.md) / **cmd**

# mirl.cli.cmd

the command set and dispatch: every command's registration and the route from argv to the
handler of the command the line names. help, --help, -h, --version and the exit codes are
mirl's own, the same as every tool of the toolchain by convention

Source: [`src/cli/cmd.mach`](../../../src/cli/cmd.mach)

Uses types from [`mirl.cli.command`](command.md).

| Functions | |
| :--- | :--- |
| [`dispatch`](#dispatch) | run the program over its arguments |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COMMANDS_N` | `usize` | `3` | length of COMMANDS |
| `COMMANDS` | `[COMMANDS_N]*mirl.cli.command.Command` | `[COMMANDS_N]*command.Command{...}` | every command a handler runs |
| `ROOT` | `std.args.Command` | `args.Command{...}` | the program's root command, which the line is read against |

## Functions

### dispatch

```mach
pub fun dispatch(a: *std.allocator.Allocator, argc: usize, argv: **u8, out: *std.io.writer.Writer, diag: *std.io.writer.Writer) i64
```

run the program over its arguments

| Parameter | |
| :--- | :--- |
| `a` | the allocator the program draws its storage from |
| `argc` | length of argv |
| `argv` | the process arguments, argv[0] the program |
| `out` | the writer of the command's output |
| `diag` | the writer of its diagnostics |
| **returns** | the exit code |

