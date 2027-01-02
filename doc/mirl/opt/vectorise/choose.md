[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **choose**

# mirl.opt.vectorise.choose

width selection and cost of guarded vector loops

Source: [`src/opt/vectorise/choose.mach`](../../../../src/opt/vectorise/choose.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.remark`](../../target/remark.md).

| Type | | |
| :--- | :--- | :--- |
| [`Tail`](#tail) | `tag` | how a lanewise loop runs the trips its narrowest level leaves |
| [`Selection`](#selection) | `rec` | vectorisation decisions fixed before the first IR edit |

| Functions | |
| :--- | :--- |
| [`unserved`](#unserved) | why no plan of a loop is computed packed, by the operation of the narrowest plan refused at one, NO_INSTRUCTION where every plan was refused at a splat, a reduction or an access |
| [`cheaper`](#cheaper) | whether `count` lanes a trip of `length` instructions takes cost less than as many trips' worth of `least` lanes a trip of `than` instructions takes: a level against the scalar loop, one lane a trip, or against a wider level |
| [`choose`](#choose) | select legal widths and guards before rewriting the loop |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TESTS` | `usize` | `32` | the most pairs of accesses the pass tests ahead of one loop |
| `MOST` | `u32` | `64` | the most lanes the pass asks a unit for |
| `STEPPING` | `u64` | `3` | the instructions a pass of a counted loop takes to step, compare and branch |
| `COPIED` | `u64` | `2` | the trips a pass of an unrolled loop runs at the least (`mirl.opt.unroll.pair`) |

## Types

### Tail

```mach
pub tag Tail: u8 {
    scalar;
    overlapping;
}
```

how a lanewise loop runs the trips its narrowest level leaves

| Case | Payload | |
| :--- | :--- | :--- |
| `scalar` |  | the loop itself, entered at the index the levels reached |
| `overlapping` |  | one more vector of the narrowest level ending at the bound, whose lanes redo trips a level ran, then the loop entered at the bound, so it runs none. only where redoing a trip changes nothing: no accumulator, and every stream it loads apart from every one it stores |

### Selection

```mach
pub rec Selection {
    levels: std.collections.vector.Vector[Level];
    accs:   std.collections.vector.Vector[Accumulator];
    tested: std.collections.vector.Vector[Pair];
    tail:   Tail;
    fixed:  opt[Span];
}
```

vectorisation decisions fixed before the first IR edit

| Field | Type | |
| :--- | :--- | :--- |
| `levels` | `std.collections.vector.Vector[Level]` | legal widths in execution order |
| `accs` | `std.collections.vector.Vector[Accumulator]` | scalar values carried between levels |
| `tested` | `std.collections.vector.Vector[Pair]` | the pairs of accesses tested ahead of the loop |
| `tail` | `Tail` | how to handle the remaining iterations |
| `fixed` | `opt[Span]` | exact iteration bounds when known |

## Functions

### unserved

```mach
pub fun unserved(x: *Run, refused: Instruction) mirl.target.remark.Cause
```

why no plan of a loop is computed packed, by the operation of the narrowest plan refused at one, NO_INSTRUCTION where
every plan was refused at a splat, a reduction or an access

### cheaper

```mach
pub fun cheaper(length: u64, count: u32, than: u64, least: u32) bool
```

whether `count` lanes a trip of `length` instructions takes cost less than as many trips' worth of `least` lanes a trip
of `than` instructions takes: a level against the scalar loop, one lane a trip, or against a wider level. it is asked
of every level, so of a loop of unknown trips as of one of known trips. the step, the comparison and the branch of
the loop itself (`STEPPING`) are counted on both sides, once in `COPIED` trips, as the unroller copies either loop.
what the levels cost ahead of the loop and after it, the splats, the tests, the reductions and the trips left over, is
spread over the trips, so it is left out here, and `choose_fixed` adds it where the trips are known

### choose

```mach
pub fun choose(x: *Run, n: u32, s: *Shape, acc: *Accesses, out: *Selection) res[bool, mirl.pass.refusal.Error]
```

select legal widths and guards before rewriting the loop

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `n` | loop number |
| `s` | loop shape |
| `acc` | ordered accesses |
| `out` | chosen plan when profitable |
| **returns** | whether to emit the plan |

