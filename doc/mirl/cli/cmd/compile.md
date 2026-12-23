[mirl](../../README.md) / [cli](../README.md) / [cmd](README.md) / **compile**

# mirl.cli.cmd.compile

`mirl compile <file> [-o <path>] [--emit <kind>]`: compile the text for a
target through mirl.target.compile and write one kind of what the
compilation makes

a kind is a row of KINDS, a stopping point as mach's --emit names it: the
module after the pass schedule, the machine form text of the laid out
functions, masc's listing of the object, the object in the format of the
target's system, through mink, the default, or the final image the target
loads as it is, which mink's link makes of the object. the command reads the
line and reports, and the compilation is the library's.

Source: [`src/cli/cmd/compile.mach`](../../../../src/cli/cmd/compile.mach)

Uses types from [`mirl.cli.command`](../command.md).

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `rec` | one kind of output, by the name mach's --emit gives it |

| Functions | |
| :--- | :--- |
| [`kind_of`](#kind_of) | the kind an --emit value names, nil for none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KINDS` | `[5]Kind` | `[5]Kind{...}` | every kind, in the order help lists them |
| `EMIT` | `std.args.Flag` | `args.Flag{...}` | the flag that names the kind of output to write |
| `OUTPUT` | `std.args.Flag` | `args.Flag{...}` | the flag that names the file the output goes to, stdout when it is not given |
| `VERIFY` | `std.args.Flag` | `args.Flag{...}` | the switch that verifies the module around every pass and every function after every stage |
| `CHECKS` | `std.args.Flag` | `args.Flag{...}` | the switch that inserts the run-time checks of what the module promises (`mirl.promise.CHECK`) |
| `RELAX` | `std.args.Flag` | `args.Flag{...}` | the switch that lets the linker relax the code, on unless negated |
| `REMARKS` | `std.args.Flag` | `args.Flag{...}` | the flags the command reads, in the order help lists them `--remarks`: write what the schedule left undone and why |
| `DEBUG` | `std.args.Flag` | `args.Flag{...}` | `--no-debug`: state no debug information in the object, whatever locations the module carries |
| `SPEC` | `std.args.Command` | `args.Command{...}` | the command's registration |
| `COMMAND` | `mirl.cli.command.Command` | `command.Command{...}` | the command as the program runs it |

## Types

### Kind

```mach
pub rec Kind {
    name:    str;
    ir:      bool;
    machine: bool;
    listing: bool;
    object:  bool;
    image:   bool;
}
```

one kind of output, by the name mach's --emit gives it

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the --emit value that names it |
| `ir` | `bool` | it is the module after the pass schedule, which stops there |
| `machine` | `bool` | it is the machine form text |
| `listing` | `bool` | it is masc's listing |
| `object` | `bool` | it is the object's bytes |
| `image` | `bool` | the object's bytes are the final image, not a relocatable object |

## Functions

### kind_of

```mach
pub fun kind_of(s: str) *Kind
```

the kind an --emit value names, nil for none

