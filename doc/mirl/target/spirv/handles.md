[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **handles**

# mirl.target.spirv.handles

the handle kinds spir-v mints, each a type its row of masc's set makes

a handle's operands are its type row's own operands in order: a type
operand is the id of its type, and a word is an enumerant or literal as the
row states it, or the id of a 32-bit unsigned constant where the row takes
an id, as a cooperative matrix's scope, rows, columns and use

Source: [`src/target/spirv/handles.mach`](../../../../src/target/spirv/handles.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `COUNT` | `usize` | `6` |  |
| `KINDS` | `[6]Minted` | `[6]Minted{...}` | sorted by name |

