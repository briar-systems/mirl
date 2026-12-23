[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **quiet**

# mirl.machine.select.quiet

whether a selection rule depends on a value of its match under a context of timing modes

one question, read by everyone who asks it: selection, as it gives way from a
rule that would put a secret where its timing depends on it
(`mirl.machine.select.engine`), the served check, as it judges whether a
vector row is timed relative to its lane-by-lane form
(`mirl.machine.select.served`), and the timing of a build's multiply
(`mirl.machine.timing.multiply`). it follows the walk of emitted code
and asks each input of a row as the walk does (`mirl.ct.latency`), tracking
which inputs carry a value over the rule's expansion itself, as
doc/machine/select.md says: a row depends on a value where an operand
position its timing depends on reads one, where it makes an access whose
data its timing depends on from one, or where a flag or a register no
operand names that it reads and its timing depends on holds one. an
instruction that reads a value leaves one in every place it writes: a
temporary, a result, a register named or not, and a flag. it leaves none in
a register that reads as zero, in one masc states it leaves a number in, as
risc-v's vstart, or in the stack pointer it moves by a stated distance. an
immediate holds no value, and neither does a place no such instruction
wrote. a copy lowers to the set's move within its class, so it
is timed as each move within the classes it may move within the build
holds. a rule is quiet when every expansion of it is, its access kinds'
among them.

Source: [`src/machine/select/quiet.mach`](../../../../src/machine/select/quiet.mach)

Uses types from [`mirl.machine.copy.move`](../copy/move.md), [`mirl.machine.select.rule`](rule.md), [`mirl.target.basis`](../../target/basis.md).

| Type | | |
| :--- | :--- | :--- |
| [`Carriers`](#carriers) | `rec` | the places that hold a value of the match partway through an expansion |
| [`Judge`](#judge) | `rec` | what the question reads besides the rule |
| [`Error`](#error) | `tag` | why a judge could not be opened |
| [`Within`](#within) | `rec` | the classes a copy a rule emits moves within: with `vector` each vector class the build holds, which every reader asks of a rule whose root gives or reads a vector, and otherwise the scalar classes of the root's lane type |

| Functions | |
| :--- | :--- |
| [`open`](#open) | open the judge of a build: its table, its set's moves and its context |
| [`close`](#close) | give back what a judge holds |
| [`quiet`](#quiet) | whether rule `r` depends on no value of its match under `timed`, in every expansion, a copy timed as the moves within the classes of `w` |
| [`moves_quiet`](#moves_quiet) | whether every move of the set within the class of holder `k` that the build admits depends on no value it moves under `timed` |
| [`emits_quiet`](#emits_quiet) | whether every row of an expansion depends on no value of the match under `timed`, a copy timed as the moves within the classes of `w` |

---

## Types

### Carriers

```mach
pub rec Carriers {
    temporaries: u32;
    results:     u32;
    convention:  bool;
    named:       bool;
    registers:   std.collections.vector.Vector[u64];
}
```

the places that hold a value of the match partway through an expansion

| Field | Type | |
| :--- | :--- | :--- |
| `temporaries` | `u32` | the temporaries, bit n the one of index n |
| `results` | `u32` | the results of the root, bit n its n-th |
| `convention` | `bool` | whether a register the convention names may, which no rule tells apart |
| `named` | `bool` | whether a register of the file does, false where `registers` holds no bit |
| `registers` | `std.collections.vector.Vector[u64]` | the registers of the file, bit n of word n / 64 its n-th row |

### Judge

```mach
pub rec Judge {
    table: *Table;
    moves: *mirl.machine.copy.move.Table;
    ctx:   *masc.core.state.Context;
    met:   std.collections.vector.Vector[bool];
    held:  Carriers;
}
```

what the question reads besides the rule

| Field | Type | |
| :--- | :--- | :--- |
| `table` | `*Table` | the selection table, whose holds name the classes a copy may move within |
| `moves` | `*mirl.machine.copy.move.Table` | the set's moves, which a copy lowers to |
| `ctx` | `*masc.core.state.Context` | the build's context, which admits a move's row |
| `met` | `std.collections.vector.Vector[bool]` | per row of the table's holds, whether the build meets its condition |
| `held` | `Carriers` | the places holding a value, of the expansion being judged alone |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    hold:  mirl.target.basis.Error;
}
```

why a judge could not be opened

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `hold` | `mirl.target.basis.Error` | the condition of a row of the table's holds could not be read |

### Within

```mach
pub rec Within {
    vector: bool;
    lane:   LaneType;
}
```

the classes a copy a rule emits moves within: with `vector` each vector
class the build holds, which every reader asks of a rule whose root gives or
reads a vector, and otherwise the scalar classes of the root's lane type

## Functions

### open

```mach
pub fun open(a: *std.allocator.Allocator, table: *Table, moves: *mirl.machine.copy.move.Table, ctx: *masc.core.state.Context) res[Judge, Error]
```

open the judge of a build: its table, its set's moves and its context

### close

```mach
pub fun close(j: *Judge)
```

give back what a judge holds

### quiet

```mach
pub fun quiet(j: *Judge, r: *Rule, timed: *masc.core.state.Context, w: Within) bool
```

whether rule `r` depends on no value of its match under `timed`, in every
expansion, a copy timed as the moves within the classes of `w`

### moves_quiet

```mach
pub fun moves_quiet(j: *Judge, k: Holder, timed: *masc.core.state.Context) bool
```

whether every move of the set within the class of holder `k` that the build
admits depends on no value it moves under `timed`

### emits_quiet

```mach
pub fun emits_quiet(j: *Judge, es: mirl.machine.select.rule.Emits, timed: *masc.core.state.Context, w: Within) bool
```

whether every row of an expansion depends on no value of the match under
`timed`, a copy timed as the moves within the classes of `w`. its
instructions run in order, so each is asked over what those before it left

