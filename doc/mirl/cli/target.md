[mirl](../README.md) / [cli](README.md) / **target**

# mirl.cli.target

the target a command compiles for: the module's own target statement, or the
one -t spells with the narrowing flags, which mink's catalog parses and
resolves and masc's instruction set checks. mirl parses no target text and
fills in no part of one itself

-t replaces the module's target statement whole, through module.retarget,
so the module is verified and compiled as one built for it, with the
extensions --ext adds. the narrowing flags narrow a spelling, so they are
refused without -t, as the statement states every part already, its
extensions included

Source: [`src/cli/target.mach`](../../../src/cli/target.mach)

Uses types from [`mirl.cli.command`](command.md), [`mirl.ir.module`](../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Asked`](#asked) | `rec` | the target a command line asks for, as the library assembles it |

| Functions | |
| :--- | :--- |
| [`viewed`](#viewed) | the views of a list of names, each a string the line holds, which the command's allocator holds |
| [`asked`](#asked-1) | the target the command line asks for: the module's statement when -t is not given, or what -t and the narrowing flags resolve to in mink's catalog, checked by masc's instruction set |
| [`facts`](#facts) | the target's facts beneath its log line, under -vv: its instruction set, system, environment, calling convention, code model and linkage (`-` where it names none) and object format, as mach's readout lists them |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TARGET` | `std.args.Flag` | `args.Flag{...}` | the flag that names the target, the module's own when it is not given |
| `ENV` | `std.args.Flag` | `args.Flag{...}` | the flag that narrows the target's environment |
| `ABI` | `std.args.Flag` | `args.Flag{...}` | the flag that narrows the target's calling convention |
| `ISA` | `std.args.Flag` | `args.Flag{...}` | the flag that narrows the target's instruction set |
| `EXT` | `std.args.Flag` | `args.Flag{...}` | the flag that names an extension the target adds to its instruction set, given once for each |
| `FACT` | `std.args.Flag` | `args.Flag{...}` | the flag that declares a fact the target's consumer states, one its host offers, given once for each |
| `CODE_MODEL` | `std.args.Flag` | `args.Flag{...}` | the flag that picks the target's code model |

## Types

### Asked

```mach
pub rec Asked {
    tuple: mirl.ir.module.Tuple;
    code:  opt[*CodeModel];
    added: Slice[str];
    facts: Slice[str];
    named: bool;
}
```

the target a command line asks for, as the library assembles it

| Field | Type | |
| :--- | :--- | :--- |
| `tuple` | `mirl.ir.module.Tuple` | the five parts, borrowing the catalog's rows and the line's text |
| `code` | `opt[*CodeModel]` | the code model, none for the one mink's hosts take |
| `added` | `Slice[str]` | the extensions added to the instruction set: those the module's target statement states, or with -t those the line adds, in its order |
| `facts` | `Slice[str]` | the facts the line declares the target's consumer states, in its order |
| `named` | `bool` | -t named it, so it replaces the module's target statement |

## Functions

### viewed

```mach
pub fun viewed(call: *mirl.cli.command.Call, names: Slice[str]) res[Slice[View], i64]
```

the views of a list of names, each a string the line holds, which the command's allocator holds

### asked

```mach
pub fun asked(call: *mirl.cli.command.Call, m: *mirl.ir.module.Module) res[Asked, i64]
```

the target the command line asks for: the module's statement when -t is not
given, or what -t and the narrowing flags resolve to in mink's catalog,
checked by masc's instruction set

| Parameter | |
| :--- | :--- |
| `call` | the command's context |
| `m` | the module, whose target statement stands when -t is not given |
| **returns** | the target asked for, or the exit code of a refusal, which is reported |

### facts

```mach
pub fun facts(rd: *Readout, tuple: mirl.ir.module.Tuple, t: *Target)
```

the target's facts beneath its log line, under -vv: its instruction set, system, environment,
calling convention, code model and linkage (`-` where it names none) and object format, as
mach's readout lists them

| Parameter | |
| :--- | :--- |
| `rd` | the command's readout |
| `tuple` | the module's target statement as it stands |
| `t` | the target assembled of it |

