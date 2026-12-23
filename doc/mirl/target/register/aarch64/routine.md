[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **routine**

# mirl.target.register.aarch64.routine

the routines aarch64's declarations name, written in its own instructions

Source: [`src/target/register/aarch64/routine.mach`](../../../../../src/target/register/aarch64/routine.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PAGES` | `Routine` | `Routine{...}` | the page probe a windows arm64 prologue calls before it moves the stack pointer past a page, by microsoft's contract: the bytes over 16 in x15, each page below the stack pointer read in turn, x15 and the stack pointer left as they were and only x16, x17 and the flags changed ("__chkstk", overview of ARM64 ABI conventions, stack) |
| `LOADED_TIMING` | `opt[Probe]` | `opt[Probe].some{...}` | the probe of the DIT mode where an image's loader or start runs the table of load-time functions, as linux, which holds the probe first in it |
| `CALLED_TIMING` | `opt[Probe]` | `opt[Probe].some{...}` | the probe of the DIT mode where nothing but the image's own code runs before it, as a freestanding image or a firmware's application, which calls it itself |

