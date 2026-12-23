[mirl](../README.md) / [cli](README.md) / **help**

# mirl.cli.help

the program's help: a command's page, or the overview as the root's, rendered by
std.args.help from the line that matched it

Source: [`src/cli/help.mach`](../../../src/cli/help.mach)

| Functions | |
| :--- | :--- |
| [`show`](#show) | write the page of the command a line matched |

---

## Functions

### show

```mach
pub fun show(out: *std.io.writer.Writer, diag: *std.io.writer.Writer, p: *std.args.Parsed) i64
```

write the page of the command a line matched

| Parameter | |
| :--- | :--- |
| `out` | the writer the page goes to |
| `diag` | the writer of the failure to write it |
| `p` | the line, its command the page's |
| **returns** | the exit code of the failure, or OK |

