[mirl](../README.md) / [cli](README.md) / **flag**

# mirl.cli.flag

the values every occurrence of a repeating flag gives, read through std.args

Source: [`src/cli/flag.mach`](../../../src/cli/flag.mach)

Uses types from [`mirl.cli.command`](command.md).

| Functions | |
| :--- | :--- |
| [`collected`](#collected) | the values every occurrence of a flag gives, in the command line's order |

---

## Functions

### collected

```mach
pub fun collected(call: *mirl.cli.command.Call, f: *std.args.Flag) res[Slice[str], i64]
```

the values every occurrence of a flag gives, in the command line's order

| Parameter | |
| :--- | :--- |
| `call` | the command's context |
| `f` | a flag the command reads |
| **returns** | the values, or the exit code of the failure to hold them |

