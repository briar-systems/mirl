[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **pair**

# mirl.opt.unroll.pair

the pair form: a counted loop run as passes of two trips, or of `WAYS` where it carries a reduction, with one test
per pass (doc/analysis/unroll.md). `paired_of` reads whether a loop takes it and `run_paired` runs it

Source: [`src/opt/unroll/pair.mach`](../../../../src/opt/unroll/pair.mach)

Uses types from [`mirl.pass.analysis.induction`](../../pass/analysis/induction.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Paired`](#paired) | `rec` | a counted loop the pair form runs as passes of trips |

| Functions | |
| :--- | :--- |
| [`paired_of`](#paired_of) | the pair form of a loop, its count read off it as it stands and every edge into it found, its passes two trips and its chains not yet read (`mirl.opt.unroll.chain.chains_of`) |
| [`counts`](#counts) | whether a pass of a loop may run `WAYS` copies: the trips left are read modulo that many off the distance to the bound (`gated`), whose bits above the parameter's width are not there to read, so the copies times the step's size may not pass what the parameter counts to |
| [`run_paired`](#run_paired) | run a counted loop in the pair form, as passes of `ways` trips: as many copies of it make the pass loop, every copy's test but one going, and the loop itself runs a trip ahead of them where the trips left are not a whole number of passes, entering the pass loop at once where it runs pairs, as a trip ahead makes the count even, and through the gate otherwise |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WAYS` | `u64` | `4` | the copies a pass of a loop carrying a reduction runs, where they pay (`mirl.opt.unroll.saving`) and its stepping parameter counts that far (`counts`): one chain of a reduction per copy, so as many partial results are in flight as an add of a few cycles' latency issued a few times a cycle keeps busy |

## Types

### Paired

```mach
pub rec Paired {
    loop:    u32;
    head:    Block;
    ct:      Counted;
    st:      mirl.pass.analysis.induction.Step;
    latch:   Block;
    entries: std.collections.vector.Vector[Source];
    bit:     u64;
    bottom:  bool;
    ways:    u64;
    chains:  std.collections.vector.Vector[Chain];
}
```

a counted loop the pair form runs as passes of trips

| Field | Type | |
| :--- | :--- | :--- |
| `loop` | `u32` | the loop, by its index in the loops analysis |
| `head` | `Block` | its header |
| `ct` | `Counted` | its count, its bound read off its compare as the loop stands (`standing`) |
| `st` | `mirl.pass.analysis.induction.Step` | its stepping parameter |
| `latch` | `Block` | its one latch |
| `entries` | `std.collections.vector.Vector[Source]` | every edge into its header from outside it |
| `bit` | `u64` | the size of its step, a power of two, the lowest bit of the distance from the start to the bound the trips are read from |
| `bottom` | `bool` | the header is the latch, so the last copy keeps its test |
| `ways` | `u64` | the copies a pass runs, a power of two: two, or `WAYS` where the loop carries a reduction its body is small enough to copy `WAYS` times for |
| `chains` | `std.collections.vector.Vector[Chain]` | the reductions it carries that take one chain per copy (`Chain`), less those a register holds across a call every trip makes (`mirl.opt.unroll.chain.join_held`) |

## Functions

### paired_of

```mach
pub fun paired_of(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, n: u32) res[opt[Paired], std.allocator.Error]
```

the pair form of a loop, its count read off it as it stands and every edge into it found, its passes two trips and
its chains not yet read (`mirl.opt.unroll.chain.chains_of`)

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `n` | the loop |
| **returns** | the plan, none where the loop is not one the form takes, or the allocator's refusal |

### counts

```mach
pub fun counts(x: *mirl.transform.region.Run, p: *Paired) bool
```

whether a pass of a loop may run `WAYS` copies: the trips left are read modulo that many off the distance to the
bound (`gated`), whose bits above the parameter's width are not there to read, so the copies times the step's size may
not pass what the parameter counts to. two copies always fit, as a step's size is at most half of what its parameter
counts to

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `p` | the plan, from `paired_of` |
| **returns** | whether it may |

### run_paired

```mach
pub fun run_paired(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, p: *Paired, exit: u32, out: *std.collections.vector.Vector[Value]) res[bool, mirl.pass.refusal.Error]
```

run a counted loop in the pair form, as passes of `ways` trips: as many copies of it make the pass loop, every copy's
test but one going, and the loop itself runs a trip ahead of them where the trips left are not a whole number of
passes, entering the pass loop at once where it runs pairs, as a trip ahead makes the count even, and through the gate
otherwise. each chain the loop carries is split into one per copy and combined where the pass loop leaves

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `p` | the plan, from `paired_of`, its ways and chains chosen |
| `exit` | the one block the loop's exits leave to, or `mirl.ir.cfg.graph.NONE` where it has no exit |
| `out` | the values of the loop read after it (`mirl.transform.region.escaping`), each routed through `exit` |
| **returns** | whether it ran the loop so, or why it was refused |

