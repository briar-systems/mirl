[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **refusal**

# mirl.ir.text.parse.refusal

where the parser refused a text, and why

Source: [`src/ir/text/parse/refusal.mach`](../../../../../src/ir/text/parse/refusal.mach)

Uses types from [`mirl.ir.text.parse.reason`](reason.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `rec` | a refusal |

| Functions | |
| :--- | :--- |
| [`describe`](#describe) | write a refusal as `line:column: reason` |

---

## Types

### Error

```mach
pub rec Error {
    line:   u32;
    column: u32;
    reason: mirl.ir.text.parse.reason.Error;
}
```

a refusal

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `u32` | the line of the text, from one |
| `column` | `u32` | the byte on that line, from one |
| `reason` | `mirl.ir.text.parse.reason.Error` | why |

## Functions

### describe

```mach
pub fun describe(w: *std.io.writer.Writer, r: Error) err[WriteError]
```

write a refusal as `line:column: reason`

