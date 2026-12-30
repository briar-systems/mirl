[mirl](../README.md) / [machine](README.md) / **effects**

# mirl.machine.effects

what each instruction of a machine function reads and writes beyond its
virtual operands, asked of masc once per function

every register and flag a row's instruction touches comes from masc's
footprint of its operand values under the context and the configuration it
states, and this module is the one place the machine form asks it. each
row an instruction stands for, one for a row and one per step for a loop,
gets an entry: the registers and flags it reads, those it writes, the flags
it leaves unspecified, each register it writes with what the write leaves,
which the storage model's kills read, and whether it changes the stack
pointer other than by its writes. a tie with
one half a register and the other virtual is read at its source half and
written at its dest half, so a virtual half's value stays its own, and every
other row is read and written at its dest half. a pseudo and an inline block
stand for no row and get no entry. liveness, the frame and the ranges read
the entries, and an instruction whose footprint masc leaves undecided
refuses them all. a stage after the effects are given back asks one
instruction's footprint at a time (`alone`).

an address contributes each assigned base, index and segment independently.
masc reads these and writes the base where the mode writes it back. a frame
slot names no register until placed, and liveness handles virtual registers.

with r rows and w words a set over the register file spans, reading the
effects asks masc 2r footprints at most and holds 3 r w words and every
write of each row.

Source: [`src/machine/effects.mach`](../../../src/machine/effects.mach)

Uses types from [`mirl.machine.instruction`](instruction.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the effects were not read |
| [`Effects`](#effects) | `rec` | the effects of a function's instructions |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`none`](#none) | effects holding nothing, which `dnit` gives back |
| [`dnit`](#dnit) | give back the effects' storage |
| [`entry`](#entry) | the entry of the k-th row instruction `i` stands for, below `instruction.rows_in` |
| [`reads`](#reads) | the registers and flags an entry reads |
| [`written`](#written) | the registers and flags an entry writes |
| [`clobbers`](#clobbers) | the flags an entry leaves unspecified |
| [`writes`](#writes) | each register an entry writes, with what the write leaves |
| [`stacked`](#stacked) | whether an entry's footprint states a change to the stack pointer |
| [`alone`](#alone) | masc's footprint of one instruction of row `r` holding `given` under `cfg` and `ctx`, filled into `fp`, each tie its dest half, for a stage after allocation that reads a few instructions once the function's effects are given back |
| [`read`](#read) | read the effects of a function's instructions |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    undecided: Undecided;
}
```

why the effects were not read

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `undecided` | `Undecided` | an instruction whose footprint masc leaves undecided, and why |

### Effects

```mach
pub rec Effects {
    words:   u32;
    first:   std.collections.vector.Vector[u32];
    sets:    std.collections.vector.Vector[u64];
    stacked: std.collections.vector.Vector[bool];
    writing: std.collections.vector.Vector[u32];
    writes:  std.collections.vector.Vector[masc.core.effect.Written];
}
```

the effects of a function's instructions

| Field | Type | |
| :--- | :--- | :--- |
| `words` | `u32` | the words a set over the register file's rows spans, 0 with no file |
| `first` | `std.collections.vector.Vector[u32]` | by instruction, its first entry, one more past the last |
| `sets` | `std.collections.vector.Vector[u64]` | by entry, its SETS sets of `words` words each |
| `stacked` | `std.collections.vector.Vector[bool]` | by entry, whether its footprint states a change to the stack pointer |
| `writing` | `std.collections.vector.Vector[u32]` | by entry, its first write, one more past the last |
| `writes` | `std.collections.vector.Vector[masc.core.effect.Written]` | every entry's writes, in entry order |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### none

```mach
pub fun none(a: *std.allocator.Allocator) Effects
```

effects holding nothing, which `dnit` gives back

### dnit

```mach
pub fun dnit(x: *Effects) err[std.allocator.Error]
```

give back the effects' storage

### entry

```mach
pub fun entry(x: *Effects, i: Instruction, k: u32) u32
```

the entry of the k-th row instruction `i` stands for, below `instruction.rows_in`

### reads

```mach
pub fun reads(x: *Effects, e: u32) masc.core.effect.Set
```

the registers and flags an entry reads

### written

```mach
pub fun written(x: *Effects, e: u32) masc.core.effect.Set
```

the registers and flags an entry writes

### clobbers

```mach
pub fun clobbers(x: *Effects, e: u32) masc.core.effect.Set
```

the flags an entry leaves unspecified

### writes

```mach
pub fun writes(x: *Effects, e: u32) Slice[masc.core.effect.Written]
```

each register an entry writes, with what the write leaves

### stacked

```mach
pub fun stacked(x: *Effects, e: u32) bool
```

whether an entry's footprint states a change to the stack pointer

### alone

```mach
pub fun alone(fp: *masc.core.footprint.Footprint, ctx: *masc.core.state.Context, r: *masc.core.row.Row, given: Slice[Operand], cfg: masc.core.config.Configured, room: *mirl.machine.instruction.Room) res[opt[*masc.core.footprint.Footprint], std.allocator.Error]
```

masc's footprint of one instruction of row `r` holding `given` under `cfg` and `ctx`, filled into `fp`, each tie its
dest half, for a stage after allocation that reads a few instructions once the function's effects are given back

| Parameter | |
| :--- | :--- |
| `fp` | the footprint to fill |
| `ctx` | the context |
| `r` | the row |
| `given` | its operands |
| `cfg` | the configuration it runs under |
| `room` | scratch for footprint_values, whose addresses may be incomplete |
| **returns** | `fp`, none where masc leaves the footprint undecided, refused only when the allocator cannot hold its writes |

### read

```mach
pub fun read(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context) res[Effects, Error]
```

read the effects of a function's instructions

| Parameter | |
| :--- | :--- |
| `a` | the allocator the effects take |
| `f` | the function |
| `ctx` | the context masc's footprints are asked under |
| **returns** | the effects, or why they were not read |

