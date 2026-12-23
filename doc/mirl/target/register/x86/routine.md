[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **routine**

# mirl.target.register.x86.routine

the routines x86-64's declarations name, written in its own instructions

Source: [`src/target/register/x86/routine.mach`](../../../../../src/target/register/x86/routine.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PAGES` | `Routine` | `Routine{...}` | the page probe a windows x64 prologue calls before it moves the stack pointer past a page, by microsoft's contract: the bytes in rax, each page from the call down to the bytes below it read in turn, as the x64 software conventions have __chkstk do (stack allocation), and every register but the flags left as it was |

