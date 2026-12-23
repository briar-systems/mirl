[mirl](../../README.md) / [machine](../README.md) / [emit](README.md) / **evidence**

# mirl.machine.emit.evidence

what the walk of constant-time code is told of a function's code as emission writes it

masc's walk judges the finished bytes of a function that requires constant time (`mirl.machine.emit.timed`), and some
of what it judges by is known only to the machine form the bytes were written from: where a value is declassified,
which declaration a call trusts, what a symbolic operand names, what a memory access states it reads, which
registers a call leaves a secret in, and which instructions are an inline block's or a timing switch's. this keeps
each as the record the walk reads, `timed.Marks`, less its place, beside the label that states it once the object is
finished.

an instruction, or a sequence masc writes as one, starts at one label, and each fact of it is kept with the step of
the sequence it is of. what is about to be written is handed over in whole before any of it is, so the label is
made the first time a fact needs it and lies right before the first byte. an inline block's instructions are
counted by its encode, so its label is made before that, and its facts are kept after.

a declassify point is of one instruction alone and covers its bytes, so it has a label of its own before its
instruction and one after it.

Source: [`src/machine/emit/evidence.mach`](../../../../src/machine/emit/evidence.mach)

Uses types from [`mirl.ct`](../../ct.md), [`mirl.ir.id`](../../ir/id.md), [`mirl.machine.emit.timed`](timed.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a fact was not kept, or its place not found |
| [`Evidence`](#evidence) | `rec` | the evidence of one emission |
| [`Keeper`](#keeper) | `rec` | what keeps the evidence of one function's code |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no evidence yet, of an emission of `m` into `b` for the build `opened`, its storage taken from `a` |
| [`dnit`](#dnit) | give back the storage of evidence |
| [`keeper`](#keeper-1) | the keeper of function `f`, whose code `code` is handed over under `context` |
| [`begin`](#begin) | keep the start of what is being written, for facts known only once it is written |
| [`symbolic`](#symbolic) | keep a symbolic operand about to be written |
| [`accesses`](#accesses) | keep each memory access of instruction `d`, about to be written in row `r` at step `step`, whose metadata states its secrecy, secret with its secret mark, public with the public flag selection keeps only on the one access it expands (`mirl.ir.opcode.row.states_access`, `states_write` and `states_copy`), or a frame extent |
| [`sequence`](#sequence) | keep what the walk takes of the `n` instructions of `list` from `from`, about to be written as one: the call site among them, the registers a call leaves a declared secret in and each instruction of the function's own switches |
| [`block`](#block) | keep what the walk takes of an inline block just written from the label `begin` placed: each of its instructions, each naming an operand whose memory holds a pointer its type states what it reaches of, and its symbolic operands |
| [`declassified`](#declassified) | keep the declassify points of instruction `at`, about to be written, where it declassifies: for a conditional branch one before it on every register operand and flag it reads, but a register reading zero, which holds no secret and which the short form of the branch masc may write does not read, and for any other instruction a copy's (`copied`) |
| [`ended`](#ended) | what was being written is written, so a declassify point of it ends here, which states the length of its instruction |
| [`settle`](#settle) | hand over the evidence of an emission, each record at the place its label lies in the finished object |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:      std.allocator.Error;
    builder:    masc.build.refusal.Refusal;
    declassify: At;
    unlabelled: mirl.ir.id.Function;
}
```

why a fact was not kept, or its place not found

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `builder` | `masc.build.refusal.Refusal` | masc's builder refused a label |
| `declassify` | `At` | a declassifying instruction leaves no point, or one of no bytes |
| `unlabelled` | `mirl.ir.id.Function` | a function with a label the finished object states no place of |

### Evidence

```mach
pub rec Evidence {
    m:        *Module;
    opened:   *Build;
    b:        *masc.build.state.Builder;
    points:   std.collections.vector.Vector[Pointed];
    closed:   usize;
    sites:    std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Site]];
    fixups:   std.collections.vector.Vector[Fixing];
    accesses: std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Stated]];
    results:  std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Result]];
    marked:   std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Marked]];
}
```

the evidence of one emission

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `opened` | `*Build` | the build it is emitted for |
| `b` | `*masc.build.state.Builder` | the builder it is written to |
| `points` | `std.collections.vector.Vector[Pointed]` | the declassify points |
| `closed` | `usize` | how many of them, the first ones, have their instruction written |
| `sites` | `std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Site]]` | the call sites |
| `fixups` | `std.collections.vector.Vector[Fixing]` | the symbolic operands |
| `accesses` | `std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Stated]]` | the memory accesses that state what they read |
| `results` | `std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Result]]` | the registers calls leave a declared secret in |
| `marked` | `std.collections.vector.Vector[Kept[mirl.machine.emit.timed.Marked]]` | the instructions the walk takes a fact of beyond their rows |

### Keeper

```mach
pub rec Keeper {
    e:        *Evidence;
    function: mirl.ir.id.Function;
    code:     *Function;
    switches: mirl.ct.Switchings;
    start:    opt[masc.build.state.Label];
}
```

what keeps the evidence of one function's code

| Field | Type | |
| :--- | :--- | :--- |
| `e` | `*Evidence` | the evidence |
| `function` | `mirl.ir.id.Function` | the function |
| `code` | `*Function` | its code |
| `switches` | `mirl.ct.Switchings` | the switches it makes, of the timing mode and of each state value its code runs under past the build's |
| `start` | `opt[masc.build.state.Label]` | the label before what is being written, none until a fact of it is kept |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator, m: *Module, opened: *Build, b: *masc.build.state.Builder) Evidence
```

no evidence yet, of an emission of `m` into `b` for the build `opened`, its storage taken from `a`

### dnit

```mach
pub fun dnit(e: *Evidence) err[std.allocator.Error]
```

give back the storage of evidence

### keeper

```mach
pub fun keeper(e: *Evidence, f: mirl.ir.id.Function, code: *Function, context: *masc.core.state.Context) Keeper
```

the keeper of function `f`, whose code `code` is handed over under `context`

### begin

```mach
pub fun begin(k: *Keeper) err[Error]
```

keep the start of what is being written, for facts known only once it is written

### symbolic

```mach
pub fun symbolic(k: *Keeper, step: u32, operand: u8, fixup: masc.core.operand.FixupKind, symbol: opt[mirl.ir.id.Symbol], addend: i64, partner: opt[masc.build.state.Label]) err[Error]
```

keep a symbolic operand about to be written

| Parameter | |
| :--- | :--- |
| `k` | the keeper |
| `step` | which instruction of what is being written it fills |
| `operand` | the operand it fills |
| `fixup` | the fixup kind it is applied as |
| `symbol` | the function or global it names, none for a low part naming its partner |
| `addend` | what it adds to the symbol |
| `partner` | the label of the instruction whose high part a low part takes, none for any other |
| **returns** | ok, or why it was not kept |

### accesses

```mach
pub fun accesses(k: *Keeper, step: u32, d: *InstructionData, r: *masc.core.row.Row) err[Error]
```

keep each memory access of instruction `d`, about to be written in row `r` at step `step`, whose metadata states its
secrecy, secret with its secret mark, public with the public flag selection keeps only on the one access it expands
(`mirl.ir.opcode.row.states_access`, `states_write` and `states_copy`), or a frame extent. an access is named as the
walk names it: by the operand the row's effect states it through, by its position in the effect for one no operand names,
then by each memory operand the effect states none of

### sequence

```mach
pub fun sequence(k: *Keeper, list: Slice[Instruction], from: usize, n: u32) err[Error]
```

keep what the walk takes of the `n` instructions of `list` from `from`, about to be written as one: the call site
among them, the registers a call leaves a declared secret in and each instruction of the function's own switches. a
call that trusts its callee (`contract.trusted`) leaves none, as its model states its results as the callee's
declaration does (`contract.results`). a declassifying instruction written with others is refused, as its point is of
one instruction alone

### block

```mach
pub fun block(k: *Keeper, x: *Inline, written: *masc.inline.Encoded) err[Error]
```

keep what the walk takes of an inline block just written from the label `begin` placed: each of its instructions,
each naming an operand whose memory holds a pointer its type states what it reaches of, and its symbolic operands

### declassified

```mach
pub fun declassified(k: *Keeper, at: Instruction) err[Error]
```

keep the declassify points of instruction `at`, about to be written, where it declassifies: for a conditional branch
one before it on every register operand and flag it reads, but a register reading zero, which holds no secret and
which the short form of the branch masc may write does not read, and for any other instruction a copy's
(`copied`). a declassifying pseudo-instruction left to emission is refused

### ended

```mach
pub fun ended(k: *Keeper) err[Error]
```

what was being written is written, so a declassify point of it ends here, which states the length of its instruction

### settle

```mach
pub fun settle(e: *Evidence, out: *mirl.machine.emit.timed.Marks) err[Error]
```

hand over the evidence of an emission, each record at the place its label lies in the finished object

| Parameter | |
| :--- | :--- |
| `e` | the evidence, its builder's layout settled |
| `out` | where the records go |
| **returns** | ok, or why one has no place |

