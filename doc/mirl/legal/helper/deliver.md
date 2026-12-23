[mirl](../../README.md) / [legal](../README.md) / [helper](README.md) / **deliver**

# mirl.legal.helper.deliver

the delivery of a helper into the module that calls it

a helper is asked for by its operation, its width and, for a conversion or
a float remainder, its number format, and for a soft conversion between two
formats the format it converts from as well. the module's symbol of the
helper's name is the helper when it is there, a delivery of it by its text,
and otherwise the helper's row is filled in for what was asked and read into
the module, with the helper its text calls delivered first. a symbol of the
name that is not such a delivery, as a definition the front end names so, is
refused, never taken for the helper. a helper a constant-time function
calls is local to the module and constant time, with the helpers it calls:
the walk of the caller read this module's copy, and no definition elsewhere
in the link may stand for a local one, as the link keeps one module's copy
of a merged one. a helper only code that requires nothing calls is neither,
since such code trusts its callees and nothing reads the helper's walk.
every number the text needs is worked out here from the target's
declarations and the format's row, so the text holds no fact of a target.

Source: [`src/legal/helper/deliver.mach`](../../../../src/legal/helper/deliver.mach)

Uses types from [`mirl.ir.type.format`](../../ir/type/format.md), [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Want`](#want) | `rec` | what a caller asks for |
| [`Number`](#number) | `rec` | the facts of a number format the texts read |

| Functions | |
| :--- | :--- |
| [`number_of`](#number_of) | the facts of a number format, refused for one that is not a signed binary encoding |
| [`power`](#power) | the bits of the power of two of an exponent a finite value of the format has |
| [`infinity`](#infinity) | the bits of positive infinity |
| [`limit`](#limit) | the bits of 2^k, or of positive infinity when every finite value is below it |
| [`delivered`](#delivered) | the module's helper of what `want` asks for, none where the module holds none: the bulk legalisation calls the shared routine of a copy or fill its delivery made (`mirl.legal.bulk.BULK`), and the routine moves its own by its loop |
| [`signature`](#signature) | the function type of the helper a want asks for: a division or a product takes two integers of its width and gives one, a float remainder two floats of its format and gives one, a fused multiply and add three, a conversion takes its integer or its float and gives the other, and a copy or fill takes its addresses or its address and byte, and its length |
| [`probe`](#probe) | the page probe the convention's prologues call under the name `name`, the module's function of that name when it defines it, and otherwise the routine `r` its row states read into the module |
| [`timing_probe`](#timing_probe) | the availability byte's probe (`mirl.ct.PROBE`) a target states, read into the module unless it holds it already, in the image's table of load-time functions at `mirl.ct.PROBE_PRIORITY` where the target states it there |
| [`deliver`](#deliver) | the helper a want asks for, read into the module unless it holds it already |

---

## Types

### Want

```mach
pub rec Want {
    operation: Operation;
    bits:      u32;
    format:    opt[mirl.ir.type.format.Format];
    space:     u32;
    source:    opt[mirl.ir.type.format.Format];
}
```

what a caller asks for

| Field | Type | |
| :--- | :--- | :--- |
| `operation` | `Operation` | what the helper does |
| `bits` | `u32` | the width of its integer, of the length of a copy or fill, or of the float of a remainder |
| `format` | `opt[mirl.ir.type.format.Format]` | the number format of a conversion's float or a remainder's |
| `space` | `u32` | the address space of a copy's or a fill's addresses |
| `source` | `opt[mirl.ir.type.format.Format]` | the number format a soft conversion between formats converts from, none for every other helper |

### Number

```mach
pub rec Number {
    name:        str;
    word:        str;
    width:       u32;
    exponent:    u32;
    significand: u32;
    precision:   u32;
    bias:        i64;
    most:        i64;
}
```

the facts of a number format the texts read

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its standard name, which a helper's name carries |
| `word` | `str` | the word the text form spells its type with |
| `width` | `u32` | its bits |
| `exponent` | `u32` | the bits of its exponent field |
| `significand` | `u32` | the stored bits of its significand |
| `precision` | `u32` | the bits of its significand, the implicit one included |
| `bias` | `i64` | its exponent bias |
| `most` | `i64` | its largest exponent of a finite value |

## Functions

### number_of

```mach
pub fun number_of(f: mirl.ir.type.format.Format) res[Number, mirl.pass.refusal.Error]
```

the facts of a number format, refused for one that is not a signed binary encoding

### power

```mach
pub fun power(n: *Number, k: i64) u64
```

the bits of the power of two of an exponent a finite value of the format has

### infinity

```mach
pub fun infinity(n: *Number) u64
```

the bits of positive infinity

### limit

```mach
pub fun limit(n: *Number, k: i64) u64
```

the bits of 2^k, or of positive infinity when every finite value is below it

### delivered

```mach
pub fun delivered(m: *Module, scratch: *std.allocator.Allocator, want: Want) res[opt[Function], mirl.pass.refusal.Error]
```

the module's helper of what `want` asks for, none where the module holds none: the bulk legalisation calls the shared
routine of a copy or fill its delivery made (`mirl.legal.bulk.BULK`), and the routine moves its own by its loop

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `scratch` | storage for the name, given back by the caller |
| `want` | what a caller asks for, a helper named by its width |

### signature

```mach
pub fun signature(m: *Module, want: Want) res[Type, mirl.pass.refusal.Error]
```

the function type of the helper a want asks for: a division or a product
takes two integers of its width and gives one, a float remainder two floats
of its format and gives one, a fused multiply and add three, a conversion takes its integer or its float and
gives the other, and a copy or fill takes its addresses or its
address and byte, and its length. the byte and the length are unsigned, so
a convention that extends a narrow integer extends them with zeros

### probe

```mach
pub fun probe(m: *Module, b: opt[*Basis], scratch: *std.allocator.Allocator, name: str, r: *Routine, local: bool) res[Function, mirl.pass.refusal.Error]
```

the page probe the convention's prologues call under the name `name`, the
module's function of that name when it defines it, and otherwise the
routine `r` its row states read into the module

### timing_probe

```mach
pub fun timing_probe(m: *Module, b: opt[*Basis], scratch: *std.allocator.Allocator, r: *Probe) res[Function, mirl.pass.refusal.Error]
```

the availability byte's probe (`mirl.ct.PROBE`) a target states, read into the module unless it holds it already, in
the image's table of load-time functions at `mirl.ct.PROBE_PRIORITY` where the target states it there

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the build it is compiled for, none for none |
| `scratch` | the allocator of what the delivery drops |
| `r` | the probe the target states |
| **returns** | the probe's function, or why it cannot be delivered, as where the module holds another function of its name |

### deliver

```mach
pub fun deliver(m: *Module, t: *Target, b: opt[*Basis], scratch: *std.allocator.Allocator, want: Want, local: bool) res[Function, mirl.pass.refusal.Error]
```

the helper a want asks for, read into the module unless it holds it already

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `t` | the target |
| `b` | the build's basis, none when the build has none |
| `scratch` | storage for the texts, which the caller gives back |
| `want` | what is asked for |
| `local` | whether a constant-time function calls it, which makes it and the helpers it calls local to the module and constant time |
| **returns** | the helper, or why it cannot be delivered, with the module holding what was read before the refusal |

