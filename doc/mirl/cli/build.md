[mirl](../README.md) / [cli](README.md) / **build**

# mirl.cli.build

what `mirl compile` reads of the line beside the output, the target, the
setting, the float relaxations and the product, and how it reports a build or
a schedule that failed

Source: [`src/cli/build.mach`](../../../src/cli/build.mach)

Uses types from [`mirl.cli.command`](command.md), [`mirl.ir.module`](../ir/module.md), [`mirl.ir.relaxation`](../ir/relaxation.md).

| Functions | |
| :--- | :--- |
| [`asked_optimise`](#asked_optimise) | the setting the command line asks for: --optimize, then each --pass over it in the line's order, the last word on a pass its own |
| [`asked_target`](#asked_target) | the target the command line asks for, see mirl.cli.target, assembled under its code model and the product --kind names |
| [`asked_floats`](#asked_floats) | the float relaxations the command line permits, none when it names none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPTIMIZE` | `std.args.Flag` | `args.Flag{...}` | the switch that runs the optimisation passes |
| `PASS` | `std.args.Flag` | `args.Flag{...}` | the flag that turns one optimisation pass on or off, by the name its record gives it, given once for each |
| `FLOAT_RELAX` | `std.args.Flag` | `args.Flag{...}` | the flag that names a float relaxation the build permits, given once for each, by its name in mirl.ir.relaxation |
| `KIND` | `std.args.Flag` | `args.Flag{...}` | the flag that names the product the code is built into |

## Functions

### asked_optimise

```mach
pub fun asked_optimise(call: *mirl.cli.command.Call) res[Optimise, i64]
```

the setting the command line asks for: --optimize, then each --pass over it in the line's order, the last
word on a pass its own

| Parameter | |
| :--- | :--- |
| `call` | the command's context |
| **returns** | the setting, or the exit code of a --pass that names no optimisation pass or says neither on nor off, which is reported with the names it may give |

### asked_target

```mach
pub fun asked_target(call: *mirl.cli.command.Call, m: *mirl.ir.module.Module, added: *Slice[str]) res[Target, i64]
```

the target the command line asks for, see mirl.cli.target, assembled under
its code model and the product --kind names

| Parameter | |
| :--- | :--- |
| `call` | the command's context |
| `m` | the module, whose target statement stands when -t is not given |
| `added` | where the extensions the line adds to the instruction set are left |
| **returns** | the target, given back by `assemble.dnit` through the command's allocator, or the exit code when the target is refused or assembles to none, which is reported with the rule it breaks |

### asked_floats

```mach
pub fun asked_floats(call: *mirl.cli.command.Call) res[mirl.ir.relaxation.Relaxations, i64]
```

the float relaxations the command line permits, none when it names none

| Parameter | |
| :--- | :--- |
| `call` | the command's context |
| **returns** | the set, or the exit code of a name no relaxation has or one named twice, which is reported naming it, or of the failure to read them |

