[mirl](../README.md) / [machine](README.md) / **compile**

# mirl.machine.compile

the compilation of a module for a register machine, see doc/machine/emit.md

this is the one entry a consumer of the library calls to turn a module the
pass schedule has run on into mink's object in memory. every function with a
body goes through the steps of STAGES in order: selection with the
convention's clobbers, the pairing of adjacent loads and stores the set's
rows name, the constant-time check of a selected function that requires
constant time, the sharing of constants, the folding of the low half of an address into the accesses at it,
allocation over the locations the machine allows, the frame, the lowering of copies to the set's moves, the establishing of the
configuration states instructions run under, the expansion of loops into
their steps, the reading and setting of a tag's case in its flag as the
function uses the flag, the writing of an instruction of a register and zero in the
set's zeroing row and the fusing of adjacent instructions the set's rows
name where what they leave unlike is dead, the writing of each instruction in
the encoding the build admits, the cleaning of the register state the
convention wants clean at calls and returns, and layout. the laid out functions are handed to masc in one
object. the sequence is stated once, here, so a step is added in one place,
and each states whether it is an optimisation a build may turn on or off by
name (`When`).
the target reaches its selection table, frame code and moves through the
record of its set in the registry the family hands in, so this names no set
and imports no registry. a checked compilation verifies every function after
every step, proves every allocation and checks every machine instruction
against its row as it is appended, and the machine form text and masc's listing are written when
asked. a function that names extensions past the build's is made under the
build's selection widened by them, as the module's table names it
(`mirl.target.widening`), whose moves and frame code the session binds once
for each distinct set. a function is made under the
convention row its signature names, the build resolving each row once: its
row places its entry and returns and decides the registers it may write
freely, those it saves and the shape of its frame and unwind records. a call
leaves undefined what the row its callee's signature names clobbers.

Source: [`src/machine/compile.mach`](../../../src/machine/compile.mach)

Uses types from [`mirl.base.stats`](../base/stats.md), [`mirl.ct`](../ct.md), [`mirl.ir.id`](../ir/id.md), [`mirl.machine.alloc.allocate`](alloc/allocate.md), [`mirl.machine.alloc.allowed`](alloc/allowed.md), [`mirl.machine.alloc.location`](alloc/location.md), [`mirl.machine.alloc.spill`](alloc/spill.md), [`mirl.machine.clean`](clean.md), [`mirl.machine.cold`](cold.md), [`mirl.machine.configure`](configure.md), [`mirl.machine.copy.lower`](copy/lower.md), [`mirl.machine.copy.move`](copy/move.md), [`mirl.machine.effects`](effects.md), [`mirl.machine.emit.handover`](emit/handover.md), [`mirl.machine.encode`](encode.md), [`mirl.machine.frame.code`](frame/code.md), [`mirl.machine.frame.finish`](frame/finish.md), [`mirl.machine.frame.lay`](frame/lay.md), [`mirl.machine.layout.lay`](layout/lay.md), [`mirl.machine.loop.expand`](loop/expand.md), [`mirl.machine.order`](order.md), [`mirl.machine.range`](range.md), [`mirl.machine.select.engine`](select/engine.md), [`mirl.machine.select.served`](select/served.md), [`mirl.machine.text.print`](text/print.md), [`mirl.machine.timing`](timing.md), [`mirl.machine.verify`](verify.md), [`mirl.target.abi.convention`](../target/abi/convention.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a module or a function of it was not compiled |
| [`Failed`](#failed) | `rec` | where in a module what refused it stands, beside why |
| [`Bound`](#bound) | `rec` | what the steps read of the target under one selection of its set: the build's own, or that widened by a set of extensions functions name past it |
| [`Scope`](#scope) | `rec` | what one function's code is made under |
| [`Under`](#under) | `rec` | a set of extensions functions name past the build's, bound once |
| [`State`](#state) | `rec` | what a build opens of its target once, before any module, which every session over the build reads and none writes: the state of the register family's build, held in the build |
| [`Session`](#session) | `rec` | what a compilation opens of one module, before any function |
| [`Context`](#context) | `rec` | what every step reads |
| [`Allocated`](#allocated) | `rec` | a function allocated, with what its allocation read |
| [`Framing`](#framing) | `rec` | a function framed, with the locations its allocation was allowed and their pool, and in a checked compilation the order of the allocated function its origins name (`mirl.machine.order`), empty in any other |
| [`Done`](#done) | `rec` | a function framed and laid out, waiting for emission |
| [`Form`](#form) | `tag` | the form a function is in between steps |
| [`Work`](#work) | `rec` | a function partway through the steps, which owns what its form holds |
| [`Run`](#run) | `def` | a step, which reads the form the steps before it left and gives the one it leaves, or refuses and leaves the form as it found it |
| [`When`](#when) | `tag` | which compilations run a step |
| [`Step`](#step) | `rec` | a step of the sequence |

| Functions | |
| :--- | :--- |
| [`whole`](#whole) | a module refused as a whole, the allocator's refusal it stands for lifted to the top |
| [`dnit`](#dnit) | give back what a function's form holds and leave it as the ir |
| [`done_dnit`](#done_dnit) | give back a laid out function |
| [`scope`](#scope-1) | what a function's code is made under: the build's context, moves, frame code and rows, or those of the set of extensions it names past the build's, and the convention row its signature names among those rows |
| [`stages`](#stages) | the steps of STAGES as a sequence |
| [`through`](#through) | one function through a sequence of steps, those due over it, verified after each when the compilation is checked |
| [`prepare`](#prepare) | open what a build reads of its target in place, once per build: the locations, the selection table checked against the schema and indexed, its vector rows judged for the build's basis, the moves and the frame code |
| [`unprepare`](#unprepare) | give back what `prepare` made of a build, once no session over it is left |
| [`compile`](#compile) | compile a module for a register machine |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STAGES` | `[16]Step` | `[16]Step{...}` | the steps every function goes through, in order |

## Types

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    foreign;
    uncarried;
    locations: mirl.machine.alloc.location.Error;
    table:     mirl.machine.select.engine.Error;
    moves:     mirl.machine.copy.move.Error;
    encodings: u32;
    code:      mirl.machine.frame.code.Error;
    emit:      mirl.machine.emit.handover.Error;
    walked:    Slice[mirl.ct.Error];
    served:    mirl.machine.select.served.Error;
    machine:   mirl.machine.text.print.Error;
    write:     std.io.writer.WriteError;
    select:    mirl.machine.select.engine.Error;
    weigh:     mirl.machine.cold.Error;
    timing:    mirl.machine.timing.Error;
    effects:   mirl.machine.effects.Error;
    pointer:   mirl.machine.frame.lay.Error;
    allowed:   mirl.machine.alloc.allowed.Error;
    allocate:  mirl.machine.alloc.allocate.Error;
    frame:     mirl.machine.frame.finish.Error;
    copies:    mirl.machine.copy.lower.Error;
    configure: mirl.machine.configure.Error;
    loops:     mirl.machine.loop.expand.Error;
    encode:    mirl.machine.encode.Error;
    clean:     mirl.machine.clean.Error;
    layout:    mirl.machine.layout.lay.Error;
    ranges:    mirl.machine.range.Error;
    verify:    mirl.machine.verify.Error;
    misplaced;
    unfinished;
    convention;
    rows: mirl.target.abi.convention.Error;
}
```

why a module or a function of it was not compiled

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `foreign` |  | the build given was opened for another target than the one given, and nothing was compiled |
| `uncarried` |  | the registry carries no record of the build's instruction set |
| `locations` | `mirl.machine.alloc.location.Error` | the locations of the target's registers and memories were refused |
| `table` | `mirl.machine.select.engine.Error` | the selection table was refused for the target |
| `moves` | `mirl.machine.copy.move.Error` | the set's moves were refused for the target |
| `encodings` | `u32` | the set's encodings are out of the order of their rows, at this place |
| `code` | `mirl.machine.frame.code.Error` | the frame code was not bound to the target's selection |
| `emit` | `mirl.machine.emit.handover.Error` | emission refused the laid out functions, naming the function of an instruction it refuses |
| `walked` | `Slice[mirl.ct.Error]` | the walk of constant-time functions' encoded code found a secret where one may hold none, could not follow the code, or found a hard function's code needs a timing mode the build does not guarantee, one for each function it refused, in the order emitted |
| `served` | `mirl.machine.select.served.Error` | a vector row the build packs that no rule of the table serves for every value of its operands |
| `machine` | `mirl.machine.text.print.Error` | the machine form text was not printed |
| `write` | `std.io.writer.WriteError` | the listing was not written |
| `select` | `mirl.machine.select.engine.Error` | selection refused a function |
| `weigh` | `mirl.machine.cold.Error` | the frequency of a selected function's blocks was not read |
| `timing` | `mirl.machine.timing.Error` | the constant-time check found a secret where the function, which requires constant time, may hold none |
| `effects` | `mirl.machine.effects.Error` | the effects of a selected function's instructions |
| `pointer` | `mirl.machine.frame.lay.Error` | the frame's need of a pointer, which the allowed set reads |
| `allowed` | `mirl.machine.alloc.allowed.Error` | the listing of the locations the allocator may assign |
| `allocate` | `mirl.machine.alloc.allocate.Error` | register allocation refused a function |
| `frame` | `mirl.machine.frame.finish.Error` | the frame refused a function |
| `copies` | `mirl.machine.copy.lower.Error` | the lowering of copies to the set's moves refused a function |
| `configure` | `mirl.machine.configure.Error` | the insertion of the instructions establishing the states the instructions run under refused a function |
| `loops` | `mirl.machine.loop.expand.Error` | the expansion of loops into their steps refused a function |
| `encode` | `mirl.machine.encode.Error` | the writing of instructions in the encodings the build admits refused a function |
| `clean` | `mirl.machine.clean.Error` | the insertion of the instruction cleaning the state the convention wants clean at calls and returns refused a function |
| `layout` | `mirl.machine.layout.lay.Error` | block layout refused a function |
| `ranges` | `mirl.machine.range.Error` | the reading of where each variable is over the framed code, before layout, refused a function |
| `verify` | `mirl.machine.verify.Error` | the verifier refused a function after the step |
| `misplaced` |  | the step reads a form of the function the steps before it did not leave |
| `unfinished` |  | the steps ended before the function was laid out |
| `convention` |  | the function's signature names a convention row its target does not state |
| `rows` | `mirl.target.abi.convention.Error` | a row of the build did not resolve through the context a set of extensions past the build's opens |

### Failed

```mach
pub rec Failed {
    function: opt[mirl.ir.id.Function];
    step:     opt[str];
    location: opt[Location];
    error:    Error;
}
```

where in a module what refused it stands, beside why

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `opt[mirl.ir.id.Function]` | the function it refused, none for the module as a whole |
| `step` | `opt[str]` | the name of the step the function was refused at or after, none when the steps ended before it was laid out or it was refused before them |
| `location` | `opt[Location]` | the source location of the instruction what refused it names, none when it names none or the instruction states none |
| `error` | `Error` | what refused it |

### Bound

```mach
pub rec Bound {
    context: *masc.core.state.Context;
    rows:    Slice[Resolved];
    moves:   mirl.machine.copy.move.Index;
    code:    mirl.machine.frame.code.Admitted;
    sizes:   mirl.machine.alloc.spill.Sizes;
    given:   std.collections.vector.Vector[Given];
    owned:   std.collections.vector.Vector[u64];
    spare:   Lists[masc.core.register.Id];
}
```

what the steps read of the target under one selection of its set: the build's own, or that widened by a set of
extensions functions name past it

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `*masc.core.state.Context` | the context the selection opens |
| `rows` | `Slice[Resolved]` | the build's rows with their registers resolved under that context, so a call clobbers every register the function may hold, lent by whoever resolved them |
| `moves` | `mirl.machine.copy.move.Index` | the set's moves indexed under that context |
| `code` | `mirl.machine.frame.code.Admitted` | the frame code bound to that context |
| `sizes` | `mirl.machine.alloc.spill.Sizes` | the slot each class spills to under that context |
| `given` | `std.collections.vector.Vector[Given]` | the locations the allocator may give under that context, as `given_all` orders them |
| `owned` | `std.collections.vector.Vector[u64]` | for each of those rows in order, the mask of the register rows a call under it clobbers, as `owned_all` makes them |
| `spare` | `Lists[masc.core.register.Id]` | for each of those rows in order, the registers its prologue and epilogues may overwrite |

### Scope

```mach
pub rec Scope {
    bound:      *Bound;
    convention: opt[*Resolved];
}
```

what one function's code is made under

| Field | Type | |
| :--- | :--- | :--- |
| `bound` | `*Bound` | what the selection its code is made under binds, the build's or that of the extensions it names |
| `convention` | `opt[*Resolved]` | the row of `bound.rows` its signature names, none for a function whose signature names a row its target does not state |

### Under

```mach
pub rec Under {
    basis: *Basis;
    bound: Bound;
}
```

a set of extensions functions name past the build's, bound once

| Field | Type | |
| :--- | :--- | :--- |
| `basis` | `*Basis` | the build's selection widened by the set, and its context, which the module's table owns |
| `bound` | `Bound` | what it binds, whose rows this owns (`convention.widened`) |

### State

```mach
pub rec State {
    a:     *std.allocator.Allocator;
    build: *Build;
    isas:  *Isas;
    isa:   *Isa;
    at:    Locations;
    index: Index;
    words: u32;
    bound: Bound;
    coded: bool;
}
```

what a build opens of its target once, before any module, which every
session over the build reads and none writes: the state of the register
family's build, held in the build

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its storage came from, which gives it back |
| `build` | `*Build` | the target's build, which the register family opened |
| `isas` | `*Isas` | the registry the family handed in, which the machine text reads too |
| `isa` | `*Isa` | the record of the build's instruction set in it |
| `at` | `Locations` | the locations of the machine's registers and the target's memories |
| `index` | `Index` | the record's selection table, checked against the schema |
| `words` | `u32` | the words of a mask over the register rows |
| `bound` | `Bound` | what the build's own selection binds, whose rows are the build's |
| `coded` | `bool` | whether the format of the build's objects writes a frame to its unwind table as windows' unwind codes, as masc reads of mink's lowering of it (`masc.emit.cfi.spelling`) |

### Session

```mach
pub rec Session {
    p:       *State;
    s:       Selector;
    w:       *Widenings;
    unders:  std.collections.vector.Vector[*Under];
    rows:    std.collections.vector.Vector[u32];
    entered: Entered;
}
```

what a compilation opens of one module, before any function

| Field | Type | |
| :--- | :--- | :--- |
| `p` | `*State` | what the build opened of its target, which outlives the session |
| `s` | `Selector` | the selector over the build's index |
| `w` | `*Widenings` | the module's table of the selection each function stands on |
| `unders` | `std.collections.vector.Vector[*Under]` | per set of the table, in its order, what the set binds |
| `rows` | `std.collections.vector.Vector[u32]` | per function of the module, the index in the build's conventions of the row its signature names, UNROWED for none |
| `entered` | `Entered` | the functions of the module an indirect branch may enter, and those whose address it takes as a value |

### Context

```mach
pub rec Context {
    a:         *std.allocator.Allocator;
    m:         *Module;
    x:         *Session;
    checked:   bool;
    stats:     opt[*Stats];
    scratch:   *mirl.machine.alloc.allocate.Scratch;
    optimise:  Optimise;
    optimized: bool;
    wrapped:   bool;
    fitted:    bool;
}
```

what every step reads

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator every step takes |
| `m` | `*Module` | the module |
| `x` | `*Session` | the session of its target |
| `checked` | `bool` | whether every function is verified after every step, every allocation proved and every machine instruction checked as it is appended |
| `stats` | `opt[*Stats]` | where the steps add their time and counts, none for none |
| `scratch` | `*mirl.machine.alloc.allocate.Scratch` | the storage every allocation of the module works in |
| `optimise` | `Optimise` | the setting, which names the optional steps turned on or off |
| `optimized` | `bool` | whether the compilation optimises, which drops the copies an allocation finds carry nothing, splits a value only read in a loop at it and shares the frame slots whose lives never meet |
| `wrapped` | `bool` | whether a frame's setup may move past the entry (`mirl.machine.frame.wrap`), as the setting has the step run |
| `fitted` | `bool` | whether layout keeps hot innermost loops within their least lines (`mirl.machine.layout.order`), as the setting has the step run |

### Allocated

```mach
pub rec Allocated {
    chosen:     Selected;
    effects:    Effects;
    facts:      Facts;
    given:      *Given;
    withheld:   Withheld;
    allocation: Allocation;
}
```

a function allocated, with what its allocation read

| Field | Type | |
| :--- | :--- | :--- |
| `chosen` | `Selected` | the selected function and the clobbers of its calls |
| `effects` | `Effects` | the effects of the selected function's instructions, which an allocation made again reads |
| `facts` | `Facts` | what the frame reads of the selected function, which it reads of the allocation too |
| `given` | `*Given` | the locations the allocator was allowed and their pool, which the frame and the lowering of copies read again, the build's or its set's |
| `withheld` | `Withheld` | the registers of the frame's that those locations leave out |
| `allocation` | `Allocation` | the allocated function |

### Framing

```mach
pub rec Framing {
    given:  *Given;
    framed: Framed;
    order:  mirl.machine.order.Order;
}
```

a function framed, with the locations its allocation was allowed and their
pool, and in a checked compilation the order of the allocated function its
origins name (`mirl.machine.order`), empty in any other

| Field | Type | |
| :--- | :--- | :--- |
| `given` | `*Given` | the locations the allocation was allowed |
| `framed` | `Framed` | the framed function |
| `order` | `mirl.machine.order.Order` | the order its origins name, empty in an unchecked compilation |

### Done

```mach
pub rec Done {
    function: mirl.ir.id.Function;
    context:  *masc.core.state.Context;
    framed:   Framed;
    laid:     Laid;
    ranges:   Ranges;
}
```

a function framed and laid out, waiting for emission

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function of the module it is the code of |
| `context` | `*masc.core.state.Context` | the context its code was made under, which it is handed over and walked under |
| `framed` | `Framed` | the framed function, laid out |
| `laid` | `Laid` | the order its blocks are emitted in |
| `ranges` | `Ranges` | where each of its variables is over its code |

### Form

```mach
pub tag Form: u8 {
    source;
    selected:  Selected;
    allocated: Allocated;
    framed:    Framing;
    laid:      Done;
}
```

the form a function is in between steps

| Case | Payload | |
| :--- | :--- | :--- |
| `source` |  | the ir, nothing made yet |
| `selected` | `Selected` | selected |
| `allocated` | `Allocated` | allocated |
| `framed` | `Framing` | framed, then with its copies lowered and its loops expanded |
| `laid` | `Done` | laid out |

### Work

```mach
pub rec Work {
    function: mirl.ir.id.Function;
    form:     Form;
    shape:    opt[Shape];
}
```

a function partway through the steps, which owns what its form holds

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.ir.id.Function` | the function of the module |
| `form` | `Form` | its form |
| `shape` | `opt[Shape]` | the selected function's shape, made after selection and dropped after the frame (`mirl.machine.shape`), none outside those steps |

### Run

```mach
pub def Run: fun(*Context, *Work) res[Form, Error]
```

a step, which reads the form the steps before it left and gives the one it
leaves, or refuses and leaves the form as it found it

### When

```mach
pub tag When: u8 {
    required;
    optimised: *Pass;
    always:    *Pass;
}
```

which compilations run a step. an optional one is an optimisation: without it the form it reads is as good a one for
the steps after it, so its record is listed among the optimisation passes (`mirl.pass.rows.optimisations`), a build
turns it on or off by its name, and a function that requires constant time goes without one that may break that
(`mirl.pass.record.Time`)

| Case | Payload | |
| :--- | :--- | :--- |
| `required` |  | every one, as no code is right without it |
| `optimised` | `*Pass` | one that optimises, unless the build names the step |
| `always` | `*Pass` | one that optimises or not, unless the build names the step |

### Step

```mach
pub rec Step {
    name:    str;
    run:     Run;
    when:    When;
    stage:   mirl.base.stats.Stage;
    scoped:  bool;
    ordered: bool;
}
```

a step of the sequence

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what the step is called, which a refusal names |
| `run` | `Run` | the step |
| `when` | `When` | the compilations that run it |
| `stage` | `mirl.base.stats.Stage` | the stage of the stats its time adds to |
| `scoped` | `bool` | its output's markers still state where its slots' storage lasts, so a checked compilation holds it to the storage rule (`mirl.machine.lifetime`). the sharing of frame slots, which the allocate step runs last, merges slots whose contents are never live at once and renames their markers with them, so from there the markers state nothing, and the allocate step checks its allocation before it shares (`allocated`) |
| `ordered` | `bool` | it takes and leaves the framed form, whose origins name the allocated function's instructions, so a checked compilation holds its output to the order of the allocated function (`mirl.machine.order`), under which the sharing was decided |

## Functions

### whole

```mach
pub fun whole(e: Error) Failed
```

a module refused as a whole, the allocator's refusal it stands for lifted to the top

### dnit

```mach
pub fun dnit(w: *Work)
```

give back what a function's form holds and leave it as the ir

### done_dnit

```mach
pub fun done_dnit(d: *Done)
```

give back a laid out function

### scope

```mach
pub fun scope(x: *Session, f: mirl.ir.id.Function) Scope
```

what a function's code is made under: the build's context, moves, frame
code and rows, or those of the set of extensions it names past the build's,
and the convention row its signature names among those rows

| Parameter | |
| :--- | :--- |
| `x` | the session |
| `f` | the function |
| **returns** | what its code is made under |

### stages

```mach
pub fun stages() Slice[Step]
```

the steps of STAGES as a sequence

### through

```mach
pub fun through(c: *Context, steps: Slice[Step], f: mirl.ir.id.Function) res[Done, Failed]
```

one function through a sequence of steps, those due over it, verified after each when the
compilation is checked

| Parameter | |
| :--- | :--- |
| `c` | what every step reads |
| `steps` | the sequence, STAGES for every compilation |
| `f` | the function |
| **returns** | the function laid out, or the step that refused it, leaving nothing to release |

### prepare

```mach
pub fun prepare(b: *Build, a: *std.allocator.Allocator, t: *Target, isas: *Isas) err[Error]
```

open what a build reads of its target in place, once per build: the
locations, the selection table checked against the schema and indexed, its
vector rows judged for the build's basis, the moves and the frame code. the
table is stated on the build, where the lowerings read it

| Parameter | |
| :--- | :--- |
| `b` | the target's build, opened for `t`, whose state it is until `unprepare` |
| `a` | the allocator its storage comes from |
| `t` | the target |
| `isas` | the registry of the sets the family carries, which outlives it |
| **returns** | ok, or why it was not made, leaving nothing to give back |

### unprepare

```mach
pub fun unprepare(b: *Build)
```

give back what `prepare` made of a build, once no session over it is left

### compile

```mach
pub fun compile(a: *std.allocator.Allocator, m: *Module, b: *Build, t: *Target, o: Options, w: *Widenings) res[mink.model.object.Object, Failed]
```

compile a module for a register machine

| Parameter | |
| :--- | :--- |
| `a` | the allocator every step and the object take |
| `m` | the module, after the pass schedule has run on it for the target |
| `b` | the target's build, which `prepare` made the state of, read and never written |
| `t` | the target |
| `o` | whether it is checked, the texts it writes besides the object, whether the linker may relax the code, which symbols are placed apart and where the time and counts are added |
| `w` | the module's table, naming the selection each function is made under |
| **returns** | mink's object in memory, or why it was not made and where |

