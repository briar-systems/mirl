[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **buffer**

# mirl.target.spirv.buffer

the instructions of a module held in the sections of its logical layout
until every one is made

a spir-v module states its capabilities, extensions and types before the
code that needs them, and its types are found while its code is walked, so
each instruction is held in the section of the logical layout it belongs to
(spir-v 1.6, 2.4 "logical layout of a module") and handed to masc in that
order once the module is whole. an instruction is a row of masc's spir-v set
and its operand values, held as slots whose lists, groups, params and
literals are runs of the buffer's own storage, so nothing points into a
vector that grows. the requirement of every row and of every enumerant an
instruction names is gathered as it is held, which is what the capabilities
and extensions the module declares are read from, each with the instruction
of the function being emitted that first named it, so a refusal of one the
selection does not hold is placed at that instruction.

Source: [`src/target/spirv/buffer.mach`](../../../../src/target/spirv/buffer.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Span`](#span) | `rec` | a run of the buffer's slots or bytes |
| [`Chosen`](#chosen) | `rec` | an enumerant and the params it takes |
| [`Slot`](#slot) | `tag` | one operand value, as masc's operand value with its runs held here |
| [`Ins`](#ins) | `rec` | one instruction |
| [`Buffer`](#buffer) | `rec` | a module's instructions |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty buffer |
| [`dnit`](#dnit) | give back a buffer's storage |
| [`run`](#run) | a run of slots, copied |
| [`ids`](#ids) | a run of id slots |
| [`immediates`](#immediates) | a run of immediate slots |
| [`text`](#text) | the bytes of a string, copied, with no terminator |
| [`words`](#words) | the bytes of a number of whole words, low byte first, its low bits the value's |
| [`need`](#need) | a requirement an instruction names, kept once with the site that first named it |
| [`need_atom`](#need_atom) | an atom an instruction needs, kept once with the site that first named it |
| [`put`](#put) | hold an instruction of a row in a section, its operand slots copied, and gather what it requires |
| [`values`](#values) | the operand values of an instruction as masc reads them, in `out`, whose storage holds what they hold within them, valid until `out` is used again |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EXTENSIONS` | `usize` | `0` | the sections of the logical layout, in order |
| `IMPORTS` | `usize` | `1` |  |
| `ENTRIES` | `usize` | `2` |  |
| `MODES` | `usize` | `3` |  |
| `STRINGS` | `usize` | `4` |  |
| `NAMES` | `usize` | `5` |  |
| `ANNOTATIONS` | `usize` | `6` |  |
| `TYPES` | `usize` | `7` |  |
| `DECLARATIONS` | `usize` | `8` |  |
| `DEFINITIONS` | `usize` | `9` |  |
| `SECTIONS` | `usize` | `10` |  |
| `EMPTY` | `Span` | `Span{...}` |  |

## Types

### Span

```mach
pub rec Span {
    at:  u32;
    len: u32;
}
```

a run of the buffer's slots or bytes

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | its first |
| `len` | `u32` | how many |

### Chosen

```mach
pub rec Chosen {
    value:  u32;
    params: Span;
}
```

an enumerant and the params it takes

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | its value, or a mask's set bits |
| `params` | `Span` | its params, a run of slots |

### Slot

```mach
pub tag Slot: u8 {
    none;
    id:        u32;
    immediate: i64;
    enumerant: Chosen;
    literal:   Span;
    list:      Span;
    group:     Span;
}
```

one operand value, as masc's operand value with its runs held here

### Ins

```mach
pub rec Ins {
    row:   u32;
    at:    u32;
    count: u32;
}
```

one instruction

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | its row of masc's spir-v set |
| `at` | `u32` | its first operand slot |
| `count` | `u32` | its operands, one per operand of the row |

### Buffer

```mach
pub rec Buffer {
    a:          *std.allocator.Allocator;
    slots:      std.collections.vector.Vector[Slot];
    bytes:      std.collections.vector.Vector[u8];
    sections:   [10]std.collections.vector.Vector[Ins];
    needs:      std.collections.vector.Vector[masc.core.requirement.Requirement];
    atoms:      std.collections.vector.Vector[masc.core.requirement.Id];
    site:       opt[At];
    need_sites: std.collections.vector.Vector[opt[At]];
    atom_sites: std.collections.vector.Vector[opt[At]];
}
```

a module's instructions

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its storage takes |
| `slots` | `std.collections.vector.Vector[Slot]` | every slot of every instruction |
| `bytes` | `std.collections.vector.Vector[u8]` | every literal's bytes |
| `sections` | `[10]std.collections.vector.Vector[Ins]` | the instructions of each section, in order |
| `needs` | `std.collections.vector.Vector[masc.core.requirement.Requirement]` | every requirement an instruction names, each once |
| `atoms` | `std.collections.vector.Vector[masc.core.requirement.Id]` | every atom an instruction needs that no requirement of masc's rows states, as the width of a scalar type |
| `site` | `opt[At]` | the instruction of a function being emitted, none while the module's own requirements are gathered |
| `need_sites` | `std.collections.vector.Vector[opt[At]]` | the site each of `needs` was first named at, by index |
| `atom_sites` | `std.collections.vector.Vector[opt[At]]` | the site each of `atoms` was first named at, by index |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Buffer
```

an empty buffer

### dnit

```mach
pub fun dnit(b: *Buffer)
```

give back a buffer's storage

### run

```mach
pub fun run(b: *Buffer, slots: *Slot, n: usize) res[Span, std.allocator.Error]
```

a run of slots, copied

### ids

```mach
pub fun ids(b: *Buffer, list: *u32, n: usize) res[Span, std.allocator.Error]
```

a run of id slots

### immediates

```mach
pub fun immediates(b: *Buffer, list: *u32, n: usize) res[Span, std.allocator.Error]
```

a run of immediate slots

### text

```mach
pub fun text(b: *Buffer, v: View) res[Span, std.allocator.Error]
```

the bytes of a string, copied, with no terminator

### words

```mach
pub fun words(b: *Buffer, value: u64, words: u32) res[Span, std.allocator.Error]
```

the bytes of a number of whole words, low byte first, its low bits the
value's

### need

```mach
pub fun need(b: *Buffer, r: masc.core.requirement.Requirement) err[std.allocator.Error]
```

a requirement an instruction names, kept once with the site that first
named it

### need_atom

```mach
pub fun need_atom(b: *Buffer, id: masc.core.requirement.Id) err[std.allocator.Error]
```

an atom an instruction needs, kept once with the site that first named it

### put

```mach
pub fun put(b: *Buffer, section: usize, r: u32, slots: *Slot, n: usize) err[std.allocator.Error]
```

hold an instruction of a row in a section, its operand slots copied, and
gather what it requires

### values

```mach
pub fun values(b: *Buffer, ins: Ins, out: *std.collections.vector.Vector[masc.core.operand.Value]) res[*masc.core.operand.Value, std.allocator.Error]
```

the operand values of an instruction as masc reads them, in `out`, whose
storage holds what they hold within them, valid until `out` is used again

