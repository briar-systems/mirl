[mirl](../../README.md) / [machine](../README.md) / [emit](README.md) / **timed**

# mirl.machine.emit.timed

the walk of the encoded code of every function that requires constant time

emission marks the code of each such function as a constant-time range of
masc's builder, which mink's object keeps in the order the functions were
emitted and lowers into the note the linker reads. once the object is made,
each range's bytes are walked by masc's walk (`mirl.ct.check`) under the
context the build encoded them under, from the secrets the function's entry
holds and the marks allocation and framing left. the entry is seeded where
its declaration says its secrets arrive (`mirl.ct.contract`): the register a
secret piece arrives in, or the bytes of the incoming argument slot it
arrives at. each frame slot marked
secret, a secret value's spill slot or a frame local a secret is stored
into, seeds at the place framing put it. a register seed is secret at entry:
every register a secret piece arrives in, and every register no piece
arrives in that the convention does not fix (`unfixed`), since what such a
register holds at entry is its caller's and may be a secret. the walk
carries secrecy from there. each secret range of every global of the module seeds
the walk as the bytes of a global off its symbol (`mirl.ct.global`), secret
for the whole function, and the walk places an access of one through the
sites emission gives it: each symbolic operand of the code, its fixup kind,
symbol and addend, at the instruction it fills, so it follows a global's
address however the code forms it, pc-relative, in a high and a low part or
through the got. each memory access whose instruction states what it reads,
from the type of the pointer the front end reads through, seeds the walk
with that secrecy at the instruction and the access (`walk.Seed.access`),
which the walk takes in place of the extents for an access it places off no
symbol and in no frame slot, as a load through a pointer parameter. each
register a call the ir declares secret leaves its result in seeds the walk
at the call's byte (`walk.Seed.after`). no other instruction seeds what it
writes: the walk derives that from what it reads, byte by byte where the ir
marks an aggregate secret whole. a
frame slot seeds the walk as a frame seed at the function's first byte, an
extent from the stack pointer there, which the walk follows through the
prologue. the return address the call pushed, and each frame slot of a fixed
place whose address never leaves the registers but as the plain base of an
access the walk follows (`mirl.machine.addressed`), are stated private for
the whole function, so no access the walk does not place in the frame and no
callee reaches it. an access that states a frame extent, as each access of a
loop a copy or fill of a slot was made into (`mirl.ir.metadata.Extent`), is
placed by a within seed in that range of its slot off the stack pointer at
entry (`walk.Seed.within`), where the walk cannot place it by its address,
and its slot stays private. every other frame local at a fixed place, whose
address the code lets out, is stated as one object (`walk.Seed.local`), public
where its ir stack slot states the type of what it holds holds no secret, and
every instruction of an inline block is marked (`walk.Seed.inline`), whose
frame accesses the walk holds below the stack pointer at entry. the walk
takes the declassify points emission made, a
branch that reads what it tests as public or an instruction that leaves what
it writes public, at the byte of the range it stands at. the walk seeds no frame memory and reads
a slot no store reaches as public, while the stack there may hold a secret
an earlier frame left, so a function whose own frame reads a slot before any
store writes it on some path from the entry is refused before it is walked,
naming the slot's alloca (`mirl.pass.analysis.slots`). an access the walk places
outside the frame and off no symbol that states nothing of what it reads
reads a secret (`masc.walk`), the obligation every caller's model of a
constant-time callee rests on.

each call site emission made is walked through a model of its callee made
from the convention of the callee's signature and the caller's frame, never
restated per target. a callee reached through a register, whose row the code
does not say, is modelled under every row a function or call of the module
is under at once, preserving only what each preserves and writing what any
writes. the callee preserves the stack pointer, the frame pointer and the
registers the convention preserves whole, reads its arguments from the
registers the call reads beyond its operands, the frame locals whose address
the code lets out, which a pointer argument may reach, and the secret
globals' ranges, writes its results, the registers the convention clobbers
and the link, each secret after the call but its result pieces, which hold
what a trusted callee's declaration states and else what reaches the call,
secret where the declaration states them so, or for a callee reached through
a register, which no declaration names, where the call's mark states its
result secret, and those locals. every register the
convention reserves and no instruction adds to is preserved, as no call
changes it, and keeps the caller's frame from its lowest
slot through the return address. memory outside that may be written with
what the callee computes, globals included. a frame the walk cannot place
from a fixed offset, as one of scaled size, keeps nothing, and one the
prologue realigns keeps its slots off the aligned origin as well.

a call trusts its callee's declaration where `contract.trusted` says so: a
direct call of a function declared constant time, in this module or another,
whose definition nothing may replace, hard where the caller is. such a model
accepts a secret where the declaration says one arrives, in the registers of
its secret pieces, at the bytes of the outgoing argument area its secret
stack pieces travel in and at the secret runs of each copy it passes by
reference, and accepts one in every addressed local and secret global it
reads. it states its callee's reads (`walk.Call.stated`), so a secret
anywhere else the callee may reach joins the call, and every byte it may
write is secret after it, without refusing it: the callee's own walk holds
it to taking what it reads there as its accesses state. a secret in a piece
the declaration says is public is refused, and so is a pointer the
declaration states reaches storage holding no secret (`contract.pointers`)
pointing into a frame local that may hold one. any other call accepts no
secret, so a secret in an argument register, any read or any memory it does
not keep refuses it, naming the callee where the call names one.

a call of a typed stream is modelled from the same decisions
(`stream_model`). it passes every value it pops, so its model names only those
a trusted callee accepts a secret in, its declaration's secret parameters',
and its extents stand off the local the code holds its frame by, the copies
and the result a callee whose result follows its arguments takes by
reference among them. the stack below what it pops and the caller's locals
are out of any callee's reach, so nothing states them.

a refusal is masc's one record at the byte of the function's code it stands
at, and code the walk cannot follow on a set that classifies its rows is not
met either. the walk reads the code under the timing modes the function's
mode admits (`mirl.ct.check`): a soft function's code may need a mode the
function switches on itself, as aarch64's dit=on, and a hard function's code
holds only under the modes the build guarantees, or is refused naming the
missing feature.

Source: [`src/machine/emit/timed.mach`](../../../../src/machine/emit/timed.mach)

Uses types from [`mirl.ct`](../../ct.md), [`mirl.ir.debug.record`](../../ir/debug/record.md), [`mirl.ir.id`](../../ir/id.md), [`mirl.machine.frame.record`](../frame/record.md), [`mirl.machine.function`](../function.md), [`mirl.target.head`](../../target/head.md).

| Type | | |
| :--- | :--- | :--- |
| [`Framed`](#framed) | `rec` | a framed function the walk reads its seeds through |
| [`Point`](#point) | `rec` | a declassify point emission made in a function's code: a branch marked as declassifying reads a place it tests as public, and a declassifying copy leaves the place it writes public |
| [`Site`](#site) | `rec` | a call site emission made in a function's code: a call, or a jump to a function, a tail call |
| [`Line`](#line) | `rec` | a line fact emission stated in a function's code: the start of a run of instructions of one source location |
| [`Stated`](#stated) | `rec` | a memory access emission wrote in a function's code whose instruction states what it reads |
| [`Fixup`](#fixup) | `rec` | a symbolic operand emission wrote in a function's code, the fixup masc's builder left there, which the walk places a symbol's address by |
| [`Result`](#result) | `rec` | a register a call the ir declares secret leaves its result in, which emission marks for the walk to seed |
| [`Fact`](#fact) | `tag` | what the walk takes of an instruction beyond its row |
| [`Marked`](#marked) | `rec` | an instruction emission wrote in a function's code that the walk takes a fact of |
| [`Marks`](#marks) | `rec` | what emission marks in the code for the walk: its declassify points, its call sites, the line facts that map an offset of the code back to the source location of its instruction, its symbolic operands, its stated memory accesses, the registers declared-secret instructions write and the instructions it takes a fact of beyond their rows |
| [`Run`](#run) | `rec` | a run of a model's registers or extents in the storage every model of a range shares |
| [`Model`](#model) | `rec` | one call model of a range, its runs into the shared storage, which moves until every model is made |
| [`Models`](#models) | `rec` | the storage of a range's call models |
| [`Addressed`](#addressed) | `rec` | the frame slot an operand of a call of a typed stream addresses: the address the operand pushes is the value of the local holding the frame's base plus `offset`, and `room` bytes from there lie within the slot, a claim of the code emitter's, which forms a slot's address from that local by constants alone, as it places a load or store of the slot |

| Functions | |
| :--- | :--- |
| [`marks`](#marks-1) | no marks yet, their storage taken from `a` |
| [`dnit`](#dnit) | give back the storage of marks |
| [`requires`](#requires) | whether a function requires constant time and has a body |
| [`models_of`](#models_of) | call models holding nothing yet, which `models_dnit` gives back |
| [`models_dnit`](#models_dnit) | give back the storage of call models |
| [`stream_results`](#stream_results) | the values a call of function `f` of a typed stream leaves its declaration states may hold a secret, each by its depth (`depths`), none where its signature does not classify or a result travels other than as one of those values |
| [`stream_model`](#stream_model) | the model of a call of a typed stream at offset `at` of its code by function `caller`, added to `x` |
| [`complete`](#complete) | the walk's model of each model of `x`, once the storage they name moves no more |
| [`callee_at`](#callee_at) | the function the model at offset `at` names, none for none or a call through a register |
| [`check`](#check) | the walk of every constant-time range of object `o`, the ranges in the order of the functions of `framed` that require constant time, as emission marked them, each requirement not met added to `out` in that order |

---

## Types

### Framed

```mach
pub rec Framed {
    function: mirl.ir.id.Function;
    context:  *masc.core.state.Context;
    decode:   *masc.core.state.Context;
    rows:     Slice[Resolved];
    code:     *mirl.machine.function.Function;
    layout:   *mirl.machine.frame.record.Layout;
}
```

a framed function the walk reads its seeds through

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function of the module |
| `context` | `*masc.core.state.Context` | the context its code was encoded under, the build's or the one its extensions past the build's open |
| `decode` | `*masc.core.state.Context` | the context the walk decodes it under, `context` with what its inline blocks' selections add, which `check` writes |
| `rows` | `Slice[Resolved]` | the build's rows with their registers resolved under `context`, which its calls were made under |
| `code` | `*mirl.machine.function.Function` | its framed machine function, laid out |
| `layout` | `*mirl.machine.frame.record.Layout` | its frame |

### Point

```mach
pub rec Point {
    function: mirl.ir.id.Function;
    at:       mink.model.object.Place;
    length:   u64;
    side:     masc.walk.Side;
    place:    masc.walk.Place;
}
```

a declassify point emission made in a function's code: a branch marked as declassifying reads a place it tests as
public, and a declassifying copy leaves the place it writes public

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function |
| `at` | `mink.model.object.Place` | where its instruction starts, in the section the code is in |
| `length` | `u64` | the bytes of its instruction as the finished object holds it, which the walk holds the instruction at `at` to |
| `side` | `masc.walk.Side` | the side of its instruction the point is on |
| `place` | `masc.walk.Place` | what it makes public |

### Site

```mach
pub rec Site {
    function:    mirl.ir.id.Function;
    at:          mink.model.object.Place;
    instruction: Instruction;
    tail:        bool;
    callee:      opt[mirl.ir.id.Declared];
    steps:       u32;
}
```

a call site emission made in a function's code: a call, or a jump to a function, a tail call

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function making the call |
| `at` | `mink.model.object.Place` | where the instruction or the sequence the call is written in starts, in the section the code is in |
| `instruction` | `Instruction` | the call, in the function's framed code |
| `tail` | `bool` | it is a tail call |
| `callee` | `opt[mirl.ir.id.Declared]` | the declaration the call trusts its callee to keep: the function it names, or the declaration a call through a register states (`Metadata.stated`), none for one stating none |
| `steps` | `u32` | how many instructions the sequence from `at` holds, the call among them |

### Line

```mach
pub rec Line {
    function: mirl.ir.id.Function;
    at:       mink.model.object.Place;
    location: opt[mirl.ir.debug.record.Location];
}
```

a line fact emission stated in a function's code: the start of a run of instructions of one source location

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function |
| `at` | `mink.model.object.Place` | where the run starts, in the section the code is in |
| `location` | `opt[mirl.ir.debug.record.Location]` | the source location of the run, none for instructions that state none |

### Stated

```mach
pub rec Stated {
    function: mirl.ir.id.Function;
    at:       mink.model.object.Place;
    step:     u32;
    access:   masc.walk.Accessor;
    secrecy:  bool;
    secret:   bool;
    extent:   Extent;
}
```

a memory access emission wrote in a function's code whose instruction states what it reads

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function |
| `at` | `mink.model.object.Place` | where the instruction or the sequence it is written in starts, in the section the code is in |
| `step` | `u32` | which instruction of that sequence makes it, 0 for its first or one written alone |
| `access` | `masc.walk.Accessor` | the access, as the walk names it |
| `secrecy` | `bool` | whether it states what it reads, secret or public |
| `secret` | `bool` | whether what it reads may hold a secret |
| `extent` | `Extent` | the frame extent it states, its slot the frame slot, length 0 for none |

### Fixup

```mach
pub rec Fixup {
    function: mirl.ir.id.Function;
    at:       mink.model.object.Place;
    step:     u32;
    operand:  u8;
    fixup:    masc.core.operand.FixupKind;
    symbol:   opt[mirl.ir.id.Symbol];
    addend:   i64;
    partner:  opt[mink.model.object.Place];
    leaves:   bool;
}
```

a symbolic operand emission wrote in a function's code, the fixup masc's builder left there, which the walk places a
symbol's address by

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function |
| `at` | `mink.model.object.Place` | where the instruction or the sequence it is written in starts, in the section the code is in |
| `step` | `u32` | which instruction of that sequence it fills, 0 for its first or one written alone |
| `operand` | `u8` | the operand of that instruction it fills |
| `fixup` | `masc.core.operand.FixupKind` | the set-local fixup kind it is applied as |
| `symbol` | `opt[mirl.ir.id.Symbol]` | the function or global it names, none for a low part naming its partner or a symbol the module does not have |
| `addend` | `i64` | what the operand adds to the symbol |
| `partner` | `opt[mink.model.object.Place]` | where the instruction starts whose high part a low part takes, none for any other |
| `leaves` | `bool` | whether what it names lies outside the function, as a symbol the text of an inline block names, so a jump to it is a tail call. false for a call site's, which its own mark states |

### Result

```mach
pub rec Result {
    function: mirl.ir.id.Function;
    at:       mink.model.object.Place;
    step:     u32;
    register: masc.core.register.Id;
}
```

a register a call the ir declares secret leaves its result in, which emission marks for the walk to seed

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function |
| `at` | `mink.model.object.Place` | where the instruction or the sequence it is written in starts, in the section the code is in |
| `step` | `u32` | which instruction of that sequence writes it, 0 for its first or one written alone |
| `register` | `masc.core.register.Id` | the register |

### Fact

```mach
pub tag Fact: u8 {
    pointer: bool;
    switch;
    inline;
}
```

what the walk takes of an instruction beyond its row

| Case | Payload | |
| :--- | :--- | :--- |
| `pointer` | `bool` | an inline block's instruction naming an operand whose memory holds a pointer, whose type states its storage holds a secret in every byte (true) or none (false), as the walk's pointer seed states it |
| `switch` |  | an instruction of the function's own timing switch, which selection placed, never an inline block's |
| `inline` |  | an instruction of an inline block, whose frame accesses the walk holds to the function's own frame |

### Marked

```mach
pub rec Marked {
    function: mirl.ir.id.Function;
    at:       mink.model.object.Place;
    step:     u32;
    fact:     Fact;
}
```

an instruction emission wrote in a function's code that the walk takes a fact of

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function |
| `at` | `mink.model.object.Place` | where the instruction or the sequence it is written in starts, in the section the code is in |
| `step` | `u32` | which instruction of that sequence it is, 0 for its first or one written alone, an inline block's counted one by one |
| `fact` | `Fact` | what the walk takes of it |

### Marks

```mach
pub rec Marks {
    points:   std.collections.vector.Vector[Point];
    sites:    std.collections.vector.Vector[Site];
    lines:    std.collections.vector.Vector[Line];
    fixups:   std.collections.vector.Vector[Fixup];
    accesses: std.collections.vector.Vector[Stated];
    results:  std.collections.vector.Vector[Result];
    marked:   std.collections.vector.Vector[Marked];
}
```

what emission marks in the code for the walk: its declassify points, its call sites, the line facts that map an
offset of the code back to the source location of its instruction, its symbolic operands, its stated memory accesses,
the registers declared-secret instructions write and the instructions it takes a fact of beyond their rows

| Field | Type | |
| :--- | :--- | :--- |
| `points` | `std.collections.vector.Vector[Point]` | the declassify points |
| `sites` | `std.collections.vector.Vector[Site]` | the call sites |
| `lines` | `std.collections.vector.Vector[Line]` | the line facts, each an offset of the code and its source location |
| `fixups` | `std.collections.vector.Vector[Fixup]` | the symbolic operands |
| `accesses` | `std.collections.vector.Vector[Stated]` | the memory accesses the ir states |
| `results` | `std.collections.vector.Vector[Result]` | the registers declared-secret instructions write |
| `marked` | `std.collections.vector.Vector[Marked]` | the instructions the walk takes a fact of beyond their rows |

### Run

```mach
pub rec Run {
    first: u32;
    len:   u32;
}
```

a run of a model's registers or extents in the storage every model of a range shares

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `u32` | the first |
| `len` | `u32` | how many |

### Model

```mach
pub rec Model {
    at:        u64;
    stated:    bool;
    callee:    opt[mirl.ir.id.Declared];
    popped:    masc.core.operand.Positions;
    preserved: Run;
    arguments: Run;
    accepted:  Run;
    written:   Run;
    results:   Run;
    memory:    Run;
    reads:     Run;
    taken:     Run;
    writes:    Run;
    kept:      Run;
    pointed:   Run;
    keeps:     bool;
    owned:     Run;
    stack:     opt[masc.core.operand.Positions];
    follows:   bool;
    argued:    Run;
    yielded:   Run;
}
```

one call model of a range, its runs into the shared storage, which moves until every model is made

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u64` | the offset of the call from the range's start |
| `stated` | `bool` | whether the call trusts its callee's declaration (`contract.trusted`), so the callee reads memory it is not named only through accesses that state their secrecy and takes a secret there as secret |
| `callee` | `opt[mirl.ir.id.Declared]` | the declaration the call trusts its callee to keep, of the function it names or stated for a call through a register, none for one stating none |
| `popped` | `masc.core.operand.Positions` | the values a call of a typed stream pops it accepts a secret in, its secret parameters', none when not trusted |
| `preserved` | `Run` | the registers it preserves |
| `arguments` | `Run` | the registers it reads its arguments from |
| `accepted` | `Run` | the argument registers it accepts a secret in, its secret parameters', each with the bytes it accepts one in, none when not trusted |
| `written` | `Run` | the registers it writes |
| `results` | `Run` | the result pieces of `results` its callee's declaration states, none when not trusted |
| `memory` | `Run` | the extents off the register its result's address travels in that its callee's declaration states public, none for a result returned by value or a call that does not trust its callee |
| `reads` | `Run` | the extents of the caller's frame it may read, and the secret globals' ranges |
| `taken` | `Run` | the extents of `reads` it accepts a secret in, none when not trusted |
| `writes` | `Run` | the extents of the caller's frame it may write |
| `kept` | `Run` | the extents of the caller's frame it keeps |
| `pointed` | `Run` | the argument registers holding a pointer its callee's declaration states reaches public storage, none when not trusted |
| `keeps` | `bool` | whether its callee writes no memory, as the page probe of a prologue |
| `owned` | `Run` | the extents of the caller's outgoing argument area no argument of the call fills, which the callee takes as its own frame |
| `stack` | `opt[masc.core.operand.Positions]` | the values a call of a typed stream pushes its callee's declaration states may hold a secret, each by its depth, none for a callee no declaration names |
| `follows` | `bool` | whether its callee's result is public where nothing it passes the arguments in holds a secret (`contract.follows`), false when not trusted |
| `argued` | `Run` | the extents holding the arguments it passes in memory, where its callee's result follows them |
| `yielded` | `Run` | the extent of the result it takes by reference, where its callee's result follows its arguments |

### Models

```mach
pub rec Models {
    models:  std.collections.vector.Vector[Model];
    ids:     std.collections.vector.Vector[masc.core.register.Id];
    extents: std.collections.vector.Vector[masc.walk.Extent];
    results: std.collections.vector.Vector[masc.walk.Result];
    pieces:  std.collections.vector.Vector[masc.walk.Piece];
    calls:   std.collections.vector.Vector[masc.walk.Call];
}
```

the storage of a range's call models

| Field | Type | |
| :--- | :--- | :--- |
| `models` | `std.collections.vector.Vector[Model]` | each model |
| `ids` | `std.collections.vector.Vector[masc.core.register.Id]` | every register the models name |
| `extents` | `std.collections.vector.Vector[masc.walk.Extent]` | every extent the models name |
| `results` | `std.collections.vector.Vector[masc.walk.Result]` | every result piece the models name |
| `pieces` | `std.collections.vector.Vector[masc.walk.Piece]` | every accepted argument register the models name, with its bytes |
| `calls` | `std.collections.vector.Vector[masc.walk.Call]` | the walk's model of each, made once the others are complete |

### Addressed

```mach
pub rec Addressed {
    offset: i64;
    room:   u64;
}
```

the frame slot an operand of a call of a typed stream addresses: the address the operand pushes is the value of the
local holding the frame's base plus `offset`, and `room` bytes from there lie within the slot, a claim of the code
emitter's, which forms a slot's address from that local by constants alone, as it places a load or store of the slot

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `i64` | from the frame's base |
| `room` | `u64` | the bytes from there to the slot's end |

## Functions

### marks

```mach
pub fun marks(a: *std.allocator.Allocator) Marks
```

no marks yet, their storage taken from `a`

### dnit

```mach
pub fun dnit(m: *Marks)
```

give back the storage of marks

### requires

```mach
pub fun requires(m: *Module, f: mirl.ir.id.Function) bool
```

whether a function requires constant time and has a body

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| **returns** | true if it does |

### models_of

```mach
pub fun models_of(a: *std.allocator.Allocator) Models
```

call models holding nothing yet, which `models_dnit` gives back

| Parameter | |
| :--- | :--- |
| `a` | the allocator every vector of the models takes |
| **returns** | the empty models |

### models_dnit

```mach
pub fun models_dnit(x: *Models)
```

give back the storage of call models

### stream_results

```mach
pub fun stream_results(a: *std.allocator.Allocator, m: *Module, b: *Build, l: *Layout, f: mirl.ir.id.Declared) res[opt[masc.core.operand.Positions], std.allocator.Error]
```

the values a call of function `f` of a typed stream leaves its declaration states may hold a secret, each by its depth
(`depths`), none where its signature does not classify or a result travels other than as one of those values. a
result returned by reference leaves none

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `m` | the module |
| `b` | the target's build |
| `l` | the layout of the module's types |
| `f` | the function, by its declaration |
| **returns** | the values, none for none, or the allocator's refusal |

### stream_model

```mach
pub fun stream_model(x: *Models, m: *Module, b: *Build, l: *Layout, caller: mirl.ir.id.Function, at: u64, callee: opt[mirl.ir.id.Declared], kept: Slice[masc.walk.Extent], touched: Slice[masc.walk.Extent], base: opt[masc.walk.Entry], address: Slice[opt[Addressed]]) err[std.allocator.Error]
```

the model of a call of a typed stream at offset `at` of its code by function `caller`, added to `x`. a stream's call
passes every value it pops, so a model names none but those it accepts. what it decides is what `model` does of
machine code, from the extents off a local the code holds its frame by

| Parameter | |
| :--- | :--- |
| `x` | the models |
| `m` | the module |
| `b` | the build |
| `l` | the module's layout |
| `caller` | the function making the call |
| `at` | the offset of the call |
| `callee` | the function the call names, none for one it reaches through a table |
| `kept` | the caller's frame, which the callee keeps |
| `touched` | the frame locals whose address the code lets out, which a pointer argument may reach |
| `base` | the local holding the frame's base, none for a function of no frame |
| `address` | the slot each operand of the call addresses, by its number, none for one that addresses none |

### complete

```mach
pub fun complete(x: *Models) err[std.allocator.Error]
```

the walk's model of each model of `x`, once the storage they name moves no more

### callee_at

```mach
pub fun callee_at(x: *Models, at: u64) opt[mirl.ir.id.Function]
```

the function the model at offset `at` names, none for none or a call through a register

| Parameter | |
| :--- | :--- |
| `x` | the models |
| `at` | the offset in the code |
| **returns** | the function |

### check

```mach
pub fun check(a: *std.allocator.Allocator, m: *Module, b: *Build, t: *Target, o: *mink.model.object.Object, framed: Slice[Framed], heads: *mirl.target.head.Heads, marks: *Marks, out: *std.collections.vector.Vector[mirl.ct.Error]) err[std.allocator.Error]
```

the walk of every constant-time range of object `o`, the ranges in the order of the functions of `framed` that
require constant time, as emission marked them, each requirement not met added to `out` in that order

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk takes |
| `m` | the module |
| `b` | the target's build, whose set and context the code was encoded under and whose conventions model its calls |
| `t` | the target, whose layout sizes an incoming argument |
| `o` | the object |
| `framed` | the frame of each function emitted, in the order emitted |
| `heads` | the selections of the module's inline blocks, read once each |
| `marks` | the declassify points, call sites, line facts, symbolic operands, stated memory accesses and declared-secret registers emission made |
| `out` | where each requirement not met goes, one for each function that meets none |
| **returns** | ok, or why the walk had no storage |

