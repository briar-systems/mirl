[mirl](../README.md) / [cli](README.md) / **layout**

# mirl.cli.layout

how every line the command line prints for a person is laid out, in the one output language
of the toolchain mach states: results, and the one written form of a duration, a size and a
count

a result is a verb from one closed table and what it acted on, on one line, then its fields
beneath it, one a line, indented INDENT, each key padded to the result's widest and GAP before
its value. a field with nothing to say is left out, so a count of zero never prints.

a number is rounded to the nearest of its last digit, and shows a tenth while it is under ten
of its unit: a size is exact bytes below a KiB, then KiB, MiB or GiB (`1.5 KiB`, `51 KiB`); a
measured duration is microseconds below a millisecond, milliseconds below a second (`1.5ms`,
`468ms`), seconds to a tenth below a minute (`18.5s`), then minutes and whole seconds. a count
of one takes the singular noun. mach's `mach.report.layout` is the reference, and the two
agree line for line.

Source: [`src/cli/layout.mach`](../../../src/cli/layout.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Text`](#text) | `rec` | storage one written value lives in while its line is written, and how much a text writer has put in it |
| [`Value`](#value) | `rec` | storage one field's value lives in while its result is written, and how much a value writer has put in it |
| [`Verb`](#verb) | `def` | what a result says was done, the word that opens it |
| [`Field`](#field) | `rec` | one line of a result's block: what the value is, then the value |

| Functions | |
| :--- | :--- |
| [`spaces`](#spaces) | write n spaces |
| [`right`](#right) | s right-aligned in `width`, spaces alone for nil |
| [`left`](#left) | s left-aligned in `width` |
| [`text_writer`](#text_writer) | a writer into t, from its start: what does not fit is dropped, and text_end closes it |
| [`text_end`](#text_end) | what a text writer wrote into t |
| [`value_writer`](#value_writer) | a writer into v, from its start: what does not fit is dropped, and value_end closes it |
| [`value_end`](#value_end) | what a value writer wrote into v |
| [`count`](#count) | a count in decimal |
| [`nonzero`](#nonzero) | a count as a field's value: nil for none, which leaves the field out |
| [`counted`](#counted) | a count with its noun, as `3 functions`, the singular for one |
| [`duration`](#duration) | a measured duration, rounded to the nearest of its last digit: a tenth below ten of microseconds or milliseconds and whole above, seconds to a tenth below a minute, then minutes and whole seconds |
| [`nanoseconds`](#nanoseconds) | a duration given in nanoseconds, written as `duration` writes one |
| [`size`](#size) | a size in bytes: exact below a KiB, then the largest binary unit it holds one of, rounded to the nearest tenth below ten of the unit and to the nearest whole above |
| [`noun`](#noun) | the noun a count takes |
| [`result`](#result) | a result: its verb and what it acted on on one line, then each field that has a value on a line of its own, indented INDENT, its key padded to the widest key shown and GAP before its value |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `GAP` | `usize` | `2` | the spaces between a key and its value |
| `INDENT` | `usize` | `2` | the spaces a result's fields are indented by |
| `TEXT_CAP` | `usize` | `48` | the room one written number, duration or size takes, its terminator included |
| `VALUE_CAP` | `usize` | `256` | the room one field's value takes when it is written of parts, as `linux-x86_64`, its terminator included |
| `CREATED` | `Verb` | `0` |  |
| `REALIZED` | `Verb` | `1` |  |
| `UPDATED` | `Verb` | `2` |  |
| `UNCHANGED` | `Verb` | `3` |  |
| `ADDED` | `Verb` | `4` |  |
| `REMOVED` | `Verb` | `5` |  |
| `BUILT` | `Verb` | `6` |  |
| `CHECKED` | `Verb` | `7` |  |
| `FORMATTED` | `Verb` | `8` |  |
| `DIFFERS` | `Verb` | `9` |  |
| `DOCUMENTED` | `Verb` | `10` |  |
| `VERIFIED` | `Verb` | `11` |  |
| `PASSED` | `Verb` | `12` |  |
| `FAILED` | `Verb` | `13` |  |
| `SKIPPED` | `Verb` | `14` |  |
| `MIGRATED` | `Verb` | `15` |  |

## Types

### Text

```mach
pub rec Text {
    bytes: [TEXT_CAP]u8;
    len:   usize;
}
```

storage one written value lives in while its line is written, and how much a text writer
has put in it

### Value

```mach
pub rec Value {
    bytes: [VALUE_CAP]u8;
    len:   usize;
}
```

storage one field's value lives in while its result is written, and how much a value writer
has put in it

### Verb

```mach
pub def Verb: u8
```

what a result says was done, the word that opens it. a verb means the same in every tool of
the toolchain that has it

### Field

```mach
pub rec Field {
    key:   str;
    value: str;
}
```

one line of a result's block: what the value is, then the value

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | the field's name, as `time` |
| `value` | `str` | what the result has for it, nil or empty for nothing, which leaves the field out |

## Functions

### spaces

```mach
pub fun spaces(w: *std.io.writer.Writer, n: usize)
```

write n spaces

### right

```mach
pub fun right(w: *std.io.writer.Writer, s: str, width: usize)
```

s right-aligned in `width`, spaces alone for nil

### left

```mach
pub fun left(w: *std.io.writer.Writer, s: str, width: usize)
```

s left-aligned in `width`

### text_writer

```mach
pub fun text_writer(t: *Text) std.io.writer.Writer
```

a writer into t, from its start: what does not fit is dropped, and text_end closes it

### text_end

```mach
pub fun text_end(t: *Text) str
```

what a text writer wrote into t

### value_writer

```mach
pub fun value_writer(v: *Value) std.io.writer.Writer
```

a writer into v, from its start: what does not fit is dropped, and value_end closes it

### value_end

```mach
pub fun value_end(v: *Value) str
```

what a value writer wrote into v

### count

```mach
pub fun count(t: *Text, n: u64) str
```

a count in decimal

### nonzero

```mach
pub fun nonzero(t: *Text, n: u64) str
```

a count as a field's value: nil for none, which leaves the field out

### counted

```mach
pub fun counted(t: *Text, n: u64, one: str, many: str) str
```

a count with its noun, as `3 functions`, the singular for one

### duration

```mach
pub fun duration(t: *Text, d: std.chrono.duration.Duration) str
```

a measured duration, rounded to the nearest of its last digit: a tenth below ten of
microseconds or milliseconds and whole above, seconds to a tenth below a minute, then minutes
and whole seconds. zero is `0us`

### nanoseconds

```mach
pub fun nanoseconds(t: *Text, n: u64) str
```

a duration given in nanoseconds, written as `duration` writes one

### size

```mach
pub fun size(t: *Text, bytes: u64) str
```

a size in bytes: exact below a KiB, then the largest binary unit it holds one of, rounded to
the nearest tenth below ten of the unit and to the nearest whole above

### noun

```mach
pub fun noun(n: u64, one: str, many: str) str
```

the noun a count takes

### result

```mach
pub fun result(w: *std.io.writer.Writer, v: Verb, subject: str, fields: *Field, n: usize)
```

a result: its verb and what it acted on on one line, then each field that has a value on a line
of its own, indented INDENT, its key padded to the widest key shown and GAP before its value

| Parameter | |
| :--- | :--- |
| `w` | where the result goes |
| `v` | what was done |
| `subject` | what it was done to |
| `fields` | the result's fields in the order they show, n of them |

