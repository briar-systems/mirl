[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **axes**

# mirl.target.wasm.axes

the webassembly rows of every axis a target is assembled from

wasm32 and wasm64 compute alike and differ in the index type of their
memory, so every row but the pointers is one for both. values live in the
locals of a function, which mirl assigns by live range, control is
structured, memory is linear and addressed physically, a function's address
is a slot of the indirect call table and every operation takes its operands
from the operand stack. the one convention is the basic c abi, and its data
layout is that abi's for each width. wasi and freestanding run wasm32 alone,
and no system of mink's catalog runs wasm64 yet, so wasm64 is a row with no
address model.

Source: [`src/target/wasm/axes.mach`](../../../../src/target/wasm/axes.mach)

Uses types from [`mirl.target.axis`](../axis.md).

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AXES` | `mirl.target.axis.Axes` | `axis.Axes{...}` | the webassembly rows of every axis |

