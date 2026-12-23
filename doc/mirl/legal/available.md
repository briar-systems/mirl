[mirl](../README.md) / [legal](README.md) / **available**

# mirl.legal.available

the end of available bodies: each function whose body is a copy of another module's definition
(`FunctionData.available`) becomes the declaration it stands for

an available body is there for the inliner alone, which runs before this pass. the module defines nothing by it, so
it must never reach a pass after the inliner or a back end, which would read it as this module's definition. the
pass runs whatever the build's setting, right after the inliner's row, so a build that does not inline drops the
bodies all the same. a call of the function stays a call of the definition the link finds elsewhere.

it changes no body that runs here, so it keeps constant time. cost: one look at every function, and the release of
each available body.

Source: [`src/legal/available.mach`](../../../src/legal/available.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AVAILABLE` | `Pass` | `Pass{...}` | the pass: a dropped body's analyses go with the function's mark |

