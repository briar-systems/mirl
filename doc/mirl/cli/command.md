[mirl](../README.md) / [cli](README.md) / **command**

# mirl.cli.command

what a command is to the program: its std.args registration, its handler, and the
context the handler runs in

a command line is `mirl <command> [file] [options]`, read by std.args' parser against the
program's root command: `--key value` or `--key=value`, `--no-key` clears a switch, and `--`
ends the options. a command that takes a file takes one, as its operand. help, the version
and the exit codes are mirl's own

Source: [`src/cli/command.mach`](../../../src/cli/command.mach)

Uses types from [`mirl.cli.layout`](layout.md), [`mirl.ir.module`](../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Call`](#call) | `rec` | the context a command's handler runs in |
| [`Command`](#command) | `rec` | one command as the program runs it: its registration and its handler |
| [`Closing`](#closing) | `rec` | the field values a command's closing result reads, written as the result is |

| Functions | |
| :--- | :--- |
| [`command_for`](#command_for) | the command whose registration a line matched, nil when none is |
| [`call_of`](#call_of) | the context a command runs in over a line read against it |
| [`level_of`](#level_of) | the readout level a line asks for: results alone, a log line per stage under -v, a line per item too under -vv and more |
| [`closing`](#closing-1) | a closing with nothing settled yet, made in place as its target's name points into it |
| [`settle`](#settle) | the command settled its target, the module's statement as it stands |
| [`failed`](#failed) | a command that refused, its diagnostic written: the block closed, then `failed` and the operand, its target, its one error, its warnings and the time since it began |
| [`target_name`](#target_name) | a target as a result and a log line name it, `sys-arch`, written into v |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HELP` | `std.args.Flag` | `args.Flag{...}` | the flag every command and the root read, asking for the page of the command matched |
| `VERBOSE` | `std.args.Flag` | `args.Flag{...}` | the flag every command reads, once for a log line per stage and twice for a line per function and the target's facts too |

## Types

### Call

```mach
pub rec Call {
    a:       *std.allocator.Allocator;
    operand: str;
    p:       *std.args.Parsed;
    rd:      *Readout;
    out:     *std.io.writer.Writer;
    report:  Out;
}
```

the context a command's handler runs in

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator the command takes its storage from |
| `operand` | `str` | the file operand, nil when the command takes none |
| `p` | `*std.args.Parsed` | the command line, read against the command, which flags are asked of |
| `rd` | `*Readout` | what the command writes for a person: its results, log lines and live line |
| `out` | `*std.io.writer.Writer` | the writer of the command's output, stdout through the readout |
| `report` | `Out` | where its diagnostics go, stderr through the readout, and the file operand |

### Command

```mach
pub rec Command {
    spec: *std.args.Command;
    run:  fun(*Call) i64;
}
```

one command as the program runs it: its registration and its handler

| Field | Type | |
| :--- | :--- | :--- |
| `spec` | `*std.args.Command` | the command's registration, a command nested under the program's root |
| `run` | `fun(*Call) i64` | the handler, whose ret is the exit code |

### Closing

```mach
pub rec Closing {
    name:     mirl.cli.layout.Value;
    target:   str;
    warnings: u64;
}
```

the field values a command's closing result reads, written as the result is

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `mirl.cli.layout.Value` | the storage the target's name is written into |
| `target` | `str` | the target the command settled, as `linux-x86_64`, nil before it settled one |
| `warnings` | `u64` | the warnings it gave |

## Functions

### command_for

```mach
pub fun command_for(rows: **Command, n: usize, spec: *std.args.Command) *Command
```

the command whose registration a line matched, nil when none is

| Parameter | |
| :--- | :--- |
| `rows` | first entry of the command list |
| `n` | length of rows |
| `spec` | the registration the line matched |

### call_of

```mach
pub fun call_of(a: *std.allocator.Allocator, p: *std.args.Parsed, rd: *Readout) Call
```

the context a command runs in over a line read against it

| Parameter | |
| :--- | :--- |
| `a` | the allocator the command takes its storage from |
| `p` | the line, read and refused nothing, which outlives the call |
| `rd` | the command's readout, which outlives the call |

### level_of

```mach
pub fun level_of(p: *std.args.Parsed) u8
```

the readout level a line asks for: results alone, a log line per stage under -v, a line per
item too under -vv and more

### closing

```mach
pub fun closing(c: *Closing)
```

a closing with nothing settled yet, made in place as its target's name points into it

### settle

```mach
pub fun settle(c: *Closing, tuple: mirl.ir.module.Tuple)
```

the command settled its target, the module's statement as it stands

### failed

```mach
pub fun failed(call: *Call, c: *Closing)
```

a command that refused, its diagnostic written: the block closed, then `failed` and the
operand, its target, its one error, its warnings and the time since it began

### target_name

```mach
pub fun target_name(v: *mirl.cli.layout.Value, tuple: mirl.ir.module.Tuple) str
```

a target as a result and a log line name it, `sys-arch`, written into v

