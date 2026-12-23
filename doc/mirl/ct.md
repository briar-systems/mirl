[mirl](README.md) / **ct**

# mirl.ct

constant time: the question a constant-time function's code asks of masc

masc's rows are the one source of every constant-time fact, and mirl states
none. a row's class (`masc.core.ct.Class`) says which of its inputs its
timing depends on, under a condition over the selection and the state axes,
and a set's timing (`masc.core.ct.Timing`) says whether its rows are
classified at all. the machine form asks of an instruction the latency
refusal of a secret in one of its inputs, read from its row's class under
the context the function runs under, and masc's walk decides the encoded
bytes under that context. a selection an inline block states adds rows to
what the walk decodes and never to what a row's timing is asked under, as
`check` says. constant-time code is compiled with every timing
mode the guarantee may assume taken as on (`assume`, mach#3872): dit=on on
aarch64, doitm=on on x86-64 and the zkt and zvkt extensions on riscv. how each comes to
hold is one table, `MODES`: the system sets doitm for every process, a
constant-time function switches dit on around its own code with the rows
its set's switch of the value states (`masc.core.switch`, placed through
`mirl.legal.timing` and selection), and zkt and zvkt are the hardware's
promises, which nothing sets. a function's mode (`mirl.ir.function.ConstantTime`) decides
how the walk reads the code. a soft function holds under every mode the
processor offers, best effort (mach briar-systems/mach#4881): the walk reads
the code under the build's context with the modes the system sets for every
process (`stated`), and where a row is refused there it reads it again with
the modes switched on or promised. a hard function holds only under the
modes the build guarantees (`guaranteed`): the system's, a switched mode
whose guarantee the build selects, and a promised extension the build
selects, a switched mode's guarantee being what the rows of its switch's
set steps require. code that holds only under a mode the build does not
guarantee is refused, naming the mode's feature (`Answer.unguaranteed`,
`missing`). the answer keys on the set's timing through
`ct.required`: a set that classifies its rows holds the requirement for the
code its walk clears, one whose timing is not guaranteed, as wasm, compiles
the code with the warning masc words once (`ct.UNGUARANTEED`), and one that
classifies none, as spir-v, refuses the requirement with the record masc
words once. code of a typed stream, as wasm's, is walked under a context
whose stream the caller has entered into the function it is the body of.
code the walk cannot follow on a set whose timing is not guaranteed
compiles with the warning as not verified, its discipline kept by mirl's own
passes. the walk's seeds, its declassify points, the model of each call its
code makes and the secrecy the machine form asks about are the caller's. a
secret reaching a callee whose model states it is not checked constant time
is refused, naming the callee where the call names one.

every site that refuses constant-time code reports the one record here,
`Refused`, which carries masc's refusal and where in a function it stands:
the ir's oblivious check (`mirl.ct.oblivious`), the machine form's latency
check, the walk of the encoded bytes and a pass that cannot keep the
requirement. code the walk cannot follow on a set that classifies its rows
is reported as `Unfollowed`, a function whose own frame reads a slot no
store reaches first as `Stale`, and a hard function whose code needs a mode
the build does not guarantee as `Unguaranteed`. a soft function compiled
with the warning is reported as `Unheld`, which the compilation returns as
data and never writes. a record of a function as a whole points at the
function's source through `location`.

Source: [`src/ct.mach`](../../src/ct.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Answer`](#answer) | `tag` | how a constant-time requirement on a function's code is answered |
| [`Held`](#held) | `tag` | how a timing mode the constant-time guarantee assumes comes to hold where the code runs |
| [`Kind`](#kind) | `tag` | where a timing mode stands in masc's sets |
| [`Setting`](#setting) | `rec` | a value of a state axis |
| [`Needs`](#needs) | `def` | the timing modes of MODES code needs, one bit per mode at its index |
| [`Timed`](#timed) | `rec` | the context a constant-time function's timing is asked under, and the storage of the selection it holds when a mode is an extension |
| [`Switching`](#switching) | `rec` | how a constant-time function of a build switches a timing mode on around its code |
| [`Switchings`](#switchings) | `rec` | the switches one function makes, the first `len` of `at`, at most one per state axis |
| [`Where`](#where) | `tag` | where in a function's code a constant-time refusal stands |
| [`Refused`](#refused) | `rec` | a function refused as constant time, the one record every site reports |
| [`Shared`](#shared) | `rec` | a piece of a parameter passed by value in which secret and public bytes travel together |
| [`Unfollowed`](#unfollowed) | `rec` | a constant-time function whose encoded code the walk could not follow, on a set that classifies its rows, so the requirement is not met |
| [`Stale`](#stale) | `rec` | a constant-time function whose own frame reads a slot no store of the function reaches first on some path from its entry (`mirl.pass.analysis.slots`), so the read takes stale stack an earlier frame may have left a secret in, which the walk seeds nothing of and reads as public |
| [`Unguaranteed`](#unguaranteed) | `rec` | a hard constant-time function whose code holds only under timing modes the build does not guarantee |
| [`Unheld`](#unheld) | `rec` | a soft constant-time function on a set that guarantees no instruction's timing, compiled with the warning worded `ct.UNGUARANTEED`, so its timing is not held |
| [`Error`](#error) | `tag` | why a constant-time requirement was not met |

| Functions | |
| :--- | :--- |
| [`latency`](#latency) | the latency refusal of a secret at input `at` of an instruction of row `row`, read from the row's class under the context `timed` the function's timing is asked under (`Timed`, from `assume`), none when its timing does not depend on that input there |
| [`plain`](#plain) | `ctx` unchanged, as a `Timed` that owns nothing |
| [`dnit`](#dnit) | give back what `t` owns |
| [`guaranteed`](#guaranteed) | the modes of MODES the build of `ctx` over `set` guarantees: every mode the system sets, a switched mode `set` states a switch of whose set steps the build admits, which the function then switches on unguarded, and a promised mode whose extension it selects |
| [`soft_guaranteed`](#soft_guaranteed) | whether the build of `ctx` over `set` guarantees every mode a soft function's code may be held under: then a soft function holds under the modes a hard one is held to, so a hard caller may trust its declaration |
| [`switching`](#switching-1) | the switch a constant-time function of the build of `ctx` over `set` makes, none where `set` states no switch of a mode a function switches |
| [`establishable`](#establishable) | the switches of state values a constant-time function of a build of `ctx` over `set` may make to hold the value its instructions' roles need: each switch `set` states of a value of a switchable axis that is no timing mode and that `ctx` does not hold, as aarch64's nep=off where the target's host does not establish it |
| [`switchings`](#switchings-1) | the switches a constant-time function whose code runs under `ctx` makes, of a build of context `build` over `set`: the timing mode's (`switching`), then each switch of a state value `ctx` holds and `build` does not, which the function switches to around its code |
| [`liftable_modes`](#liftable_modes) | the modes of MODES the set of `ctx` has that the system does not set: those a function switches on and those the hardware promises |
| [`under`](#under) | `t` made the context `ctx` with every mode the system sets and the modes of `n` set, as the walk reads timing under them |
| [`stated`](#stated) | the context a constant-time function is checked under before any mode it may need: `ctx` with every mode the system sets for every process, each a state axis value |
| [`assume`](#assume) | `t` made the context the machine form asks a constant-time function's rows under: `ctx` with every timing mode of MODES its set has set, the one place that context is made |
| [`check`](#check) | how the constant-time requirement of mode `mode` on the encoded code `code` is answered, from the secrets `secrets`, public again only at the declassify points `public` states (`walk.NO_DECLASSIFIED` for none), each call walked through the model `calls` states of its callee (`walk.NO_CALLS` for none, every call then walked as one with no model) |
| [`missing`](#missing) | the features that guarantee the modes of `n` of `set`, spelled onto `out` apart by a comma, nothing for none |
| [`fresh`](#fresh) | the refusal of function `f` of `m`, laid out by `l`, when its own frame reads a slot no store of it reaches first, which its walk would take as public, naming the slot's alloca, none when it reads none |
| [`location`](#location) | the source location a record of function `f` of `m` as a whole points at: the first location its body states, its blocks and their instructions taken in order, none when it states none, as the module's debug records state no location of a function itself |
| [`refused`](#refused-1) | the refusal of a function at `at` with masc's record `r`, at the source location `l` |
| [`spell`](#spell) | the one wording of `r` spelled onto `out`, with what of a condition its context lacked |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AVAILABLE` | `str` | `"__mach_timing_available"` | the byte that says whether a constant-time function may switch the timing mode it switches on, 1 when the processor provides it and the process may switch it, 0 otherwise, one in each image and seen from no other |
| `PROBE` | `str` | `"__mach_timing_probe"` | the function that sets the availability byte from what the processor reports, delivered with it where the target states one (`mirl.target.axis.Probe`), which an image that runs no table of load-time functions calls itself |
| `PROBE_PRIORITY` | `u32` | `0` | the priority the probe has in the image's table of load-time functions where the target states it there, the lowest, so it runs before every other function of the table |
| `NO_NEEDS` | `Needs` | `0` | no mode |
| `MODE_COUNT` | `usize` | `$length_of(MODES)` | how many modes MODES holds, the bits of `Needs` |

## Types

### Answer

```mach
pub tag Answer: u8 {
    held;
    warned:       opt[masc.walk.Unread];
    refused:      masc.walk.Finding;
    unread:       masc.walk.Unread;
    unguaranteed: Needs;
}
```

how a constant-time requirement on a function's code is answered

| Case | Payload | |
| :--- | :--- | :--- |
| `held` |  | the set classifies its rows and the walk cleared the code, which compiles |
| `warned` | `opt[masc.walk.Unread]` | the set cannot guarantee any instruction's timing, so the code of a soft function compiles with the warning worded `ct.UNGUARANTEED`, stating no guarantee. none when the walk followed the code and found no secret where it may hold none, and why not when the walk could not follow it |
| `refused` | `masc.walk.Finding` | the requirement is refused with masc's one record: a secret the walk found where the code may hold none under every timing mode the function's mode admits, or a set that classifies no instruction's timing, at offset 0 |
| `unread` | `masc.walk.Unread` | the set classifies its rows and the walk could not follow the code, so nothing is decided and the requirement is not met |
| `unguaranteed` | `Needs` | the code of a hard function holds only under the timing modes these name, which the build does not guarantee, or none of them when the set guarantees no instruction's timing at all |

### Held

```mach
pub tag Held: u8 {
    stated;
    switched;
    promised;
}
```

how a timing mode the constant-time guarantee assumes comes to hold where the code runs

| Case | Payload | |
| :--- | :--- | :--- |
| `stated` |  | the system sets it for every process, so every constant-time function is checked under it. a state axis value only, as an extension the system states is the build's own set |
| `switched` |  | a constant-time function switches it on around its own code with the rows its set's switch of the value states, where the processor has it, which a build guarantees by admitting the rows of the switch's set steps. a state axis value only |
| `promised` |  | the hardware promises it and nothing sets it, where the processor has the mode's extension, which a build guarantees by selecting it. an extension only |

### Kind

```mach
pub tag Kind: u8 {
    axis:      Setting;
    extension: str;
}
```

where a timing mode stands in masc's sets

| Case | Payload | |
| :--- | :--- | :--- |
| `axis` | `Setting` | a value of a state axis, by the axis's name and the value's |
| `extension` | `str` | an extension of the set's catalog, by name, whose requirement a row's timing is gated on |

### Setting

```mach
pub rec Setting {
    name:  str;
    value: str;
}
```

a value of a state axis

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the axis's name in masc's rows |
| `value` | `str` | the value's name |

### Needs

```mach
pub def Needs: u32
```

the timing modes of MODES code needs, one bit per mode at its index

### Timed

```mach
pub rec Timed {
    context:   masc.core.state.Context;
    selection: masc.core.extension.Selection;
    owned:     bool;
}
```

the context a constant-time function's timing is asked under, and the storage of the selection it holds when a mode
is an extension

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `masc.core.state.Context` | the context, whose selection is `selection` when `owned` |
| `selection` | `masc.core.extension.Selection` | the build's selection with the extensions of the modes taken as on |
| `owned` | `bool` | whether `selection` holds storage `dnit` gives back |

### Switching

```mach
pub rec Switching {
    switch:     *masc.core.switch.Switch;
    state:      masc.core.requirement.Id;
    guaranteed: bool;
}
```

how a constant-time function of a build switches a timing mode on around its code

| Field | Type | |
| :--- | :--- | :--- |
| `switch` | `*masc.core.switch.Switch` | the set's switch of the mode's state value |
| `state` | `masc.core.requirement.Id` | that value's atom |
| `guaranteed` | `bool` | the build admits every row of the switch's set steps, so the processor has the mode and the switch reads no availability |

### Switchings

```mach
pub rec Switchings {
    at:  [state.MAX_AXES]Switching;
    len: u32;
}
```

the switches one function makes, the first `len` of `at`, at most one per state axis

### Where

```mach
pub tag Where: u8 {
    instruction: u32;
    offset:      u64;
    whole;
}
```

where in a function's code a constant-time refusal stands

| Case | Payload | |
| :--- | :--- | :--- |
| `instruction` | `u32` | an instruction of the ir or of the machine form, by its index |
| `offset` | `u64` | a byte of the encoded code, from the function's start |
| `whole` |  | the function as a whole, as a set that classifies no timing refuses it |

### Refused

```mach
pub rec Refused {
    function: Function;
    at:       Where;
    refusal:  masc.core.ct.Refusal;
    callee:   opt[Function];
    location: opt[Location];
    shared:   opt[Shared];
}
```

a function refused as constant time, the one record every site reports

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `at` | `Where` | where in its code |
| `refusal` | `masc.core.ct.Refusal` | masc's record, worded once |
| `callee` | `opt[Function]` | the callee a secret reached, for a refusal worded `ct.UNCHECKED` (not checked constant time) or `ct.UNDECLARED` (checked, its declaration stating public what the secret reached) of a call that names one, none otherwise |
| `location` | `opt[Location]` | the source location of the instruction it stands at, an encoded offset's mapped through the line facts emission stated, the function's (`location`) for the function as a whole, none for none |
| `shared` | `opt[Shared]` | for a refusal of the walk, a piece of a parameter passed by value that carries secret and public bytes in one register of no general class, which the walk holds secret whole, so a public member there reads as secret, none where no piece does |

### Shared

```mach
pub rec Shared {
    parameter: u32;
    offset:    u64;
    length:    u64;
}
```

a piece of a parameter passed by value in which secret and public bytes travel together

| Field | Type | |
| :--- | :--- | :--- |
| `parameter` | `u32` | the parameter's position |
| `offset` | `u64` | the first byte of the piece in the parameter |
| `length` | `u64` | the bytes of the piece |

### Unfollowed

```mach
pub rec Unfollowed {
    function: Function;
    unread:   masc.walk.Unread;
    location: opt[Location];
}
```

a constant-time function whose encoded code the walk could not follow, on a set that classifies its rows, so the
requirement is not met

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `unread` | `masc.walk.Unread` | why and where, in the walk's words |
| `location` | `opt[Location]` | the source location of the instruction at the offset it stopped at, none for none |

### Stale

```mach
pub rec Stale {
    function: Function;
    at:       Where;
    location: opt[Location];
}
```

a constant-time function whose own frame reads a slot no store of the function reaches first on some path from its
entry (`mirl.pass.analysis.slots`), so the read takes stale stack an earlier frame may have left a secret in, which the walk
seeds nothing of and reads as public

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `at` | `Where` | the alloca of the slot, or the function as a whole where its slots could not be found |
| `location` | `opt[Location]` | the alloca's source location, none for none |

### Unguaranteed

```mach
pub rec Unguaranteed {
    function: Function;
    needs:    Needs;
    set:      *masc.core.set.Set;
    location: opt[Location];
}
```

a hard constant-time function whose code holds only under timing modes the build does not guarantee

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `needs` | `Needs` | the modes, each named by the feature that guarantees it (`missing`), none when the set guarantees no instruction's timing under any mode |
| `set` | `*masc.core.set.Set` | the instruction set the function's code is of |
| `location` | `opt[Location]` | the function's source location (`location`), none for none |

### Unheld

```mach
pub rec Unheld {
    function: Function;
    location: opt[Location];
    unread:   opt[masc.walk.Unread];
}
```

a soft constant-time function on a set that guarantees no instruction's timing, compiled with the warning worded
`ct.UNGUARANTEED`, so its timing is not held

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `location` | `opt[Location]` | the function's source location (`location`), none for none |
| `unread` | `opt[masc.walk.Unread]` | what the walk could not follow, when it could not, which leaves its code not verified |

### Error

```mach
pub tag Error: u8 {
    refused:      Refused;
    unfollowed:   Unfollowed;
    unguaranteed: Unguaranteed;
}
```

why a constant-time requirement was not met

| Case | Payload | |
| :--- | :--- | :--- |
| `refused` | `Refused` | a secret where the code may hold none, or a set that classifies no timing |
| `unfollowed` | `Unfollowed` | the walk could not follow the code |
| `unguaranteed` | `Unguaranteed` | a hard function's code needs a timing mode the build does not guarantee |

## Functions

### latency

```mach
pub fun latency(row: *masc.core.row.Row, timed: *masc.core.state.Context, at: masc.core.ct.Input) opt[masc.core.ct.Refusal]
```

the latency refusal of a secret at input `at` of an instruction of row `row`, read from the row's class under the
context `timed` the function's timing is asked under (`Timed`, from `assume`), none when its timing does not depend
on that input there

### plain

```mach
pub fun plain(ctx: *masc.core.state.Context) Timed
```

`ctx` unchanged, as a `Timed` that owns nothing

### dnit

```mach
pub fun dnit(t: *Timed)
```

give back what `t` owns

### guaranteed

```mach
pub fun guaranteed(set: *masc.core.set.Set, ctx: *masc.core.state.Context) Needs
```

the modes of MODES the build of `ctx` over `set` guarantees: every mode the system sets, a switched mode `set` states
a switch of whose set steps the build admits, which the function then switches on unguarded, and a promised mode
whose extension it selects

### soft_guaranteed

```mach
pub fun soft_guaranteed(set: *masc.core.set.Set, ctx: *masc.core.state.Context) bool
```

whether the build of `ctx` over `set` guarantees every mode a soft function's code may be held under: then a soft
function holds under the modes a hard one is held to, so a hard caller may trust its declaration

### switching

```mach
pub fun switching(set: *masc.core.set.Set, ctx: *masc.core.state.Context) opt[Switching]
```

the switch a constant-time function of the build of `ctx` over `set` makes, none where `set` states no switch of a
mode a function switches

### establishable

```mach
pub fun establishable(set: *masc.core.set.Set, ctx: *masc.core.state.Context) Switchings
```

the switches of state values a constant-time function of a build of `ctx` over `set` may make to hold the value its
instructions' roles need: each switch `set` states of a value of a switchable axis that is no timing mode and that
`ctx` does not hold, as aarch64's nep=off where the target's host does not establish it. a function makes one only
where an instruction of its code uses an operand under the value `ctx` holds otherwise than under the switch's
(`mirl.legal.timing`)

### switchings

```mach
pub fun switchings(set: *masc.core.set.Set, ctx: *masc.core.state.Context, build: *masc.core.state.Context) Switchings
```

the switches a constant-time function whose code runs under `ctx` makes, of a build of context `build` over `set`:
the timing mode's (`switching`), then each switch of a state value `ctx` holds and `build` does not, which the
function switches to around its code

### liftable_modes

```mach
pub fun liftable_modes(ctx: *masc.core.state.Context) Needs
```

the modes of MODES the set of `ctx` has that the system does not set: those a function switches on and those the
hardware promises

### under

```mach
pub fun under(a: *std.allocator.Allocator, ctx: *masc.core.state.Context, n: Needs, t: *Timed) err[std.allocator.Error]
```

`t` made the context `ctx` with every mode the system sets and the modes of `n` set, as the walk reads timing under
them

| Parameter | |
| :--- | :--- |
| `a` | the allocator |
| `ctx` | the context the function runs under |
| `n` | the modes to set past the system's |
| `t` | from `plain`, which `dnit` gives back |
| **returns** | ok, or that the context had no storage |

### stated

```mach
pub fun stated(ctx: *masc.core.state.Context) masc.core.state.Context
```

the context a constant-time function is checked under before any mode it may need: `ctx` with every mode the
system sets for every process, each a state axis value

### assume

```mach
pub fun assume(a: *std.allocator.Allocator, ctx: *masc.core.state.Context, t: *Timed) err[std.allocator.Error]
```

`t` made the context the machine form asks a constant-time function's rows under: `ctx` with every timing mode of
MODES its set has set, the one place that context is made. it changes what a row's timing is gated on and nothing
an instruction is selected or encoded by

| Parameter | |
| :--- | :--- |
| `a` | the allocator |
| `ctx` | the context the function runs under |
| `t` | from `plain`, which `dnit` gives back |
| **returns** | ok, or that the context had no storage |

### check

```mach
pub fun check(a: *std.allocator.Allocator, code: *masc.walk.Code, ctx: *masc.core.state.Context, decode: *masc.core.state.Context, gated: masc.core.requirement.Ids, build: *masc.core.state.Context, secrets: *masc.walk.Secrets, public: *masc.walk.Declassified, calls: *masc.walk.Calls, results: *masc.walk.Results, mode: ConstantTime) res[Answer, std.allocator.Error]
```

how the constant-time requirement of mode `mode` on the encoded code `code` is answered, from the secrets
`secrets`, public again only at the declassify points `public` states (`walk.NO_DECLASSIFIED` for none), each call
walked through the model `calls` states of its callee (`walk.NO_CALLS` for none, every call then walked as one with
no model). the code is walked under the context `ctx` the function runs under with the modes the system sets for
every process (`stated`) for a soft function and with the modes the build of context `build` guarantees
(`guaranteed`) for a hard one, read off the build's selection and never off the extensions a function names past
it, which the switch's own instructions widen it by (`mirl.legal.timing`). code a row of which is refused there for
its latency is walked again with the other modes the set has. a soft function holds where it holds then, and a hard one is refused as unguaranteed, naming those modes. a hard function
on a set that guarantees no instruction's timing is refused as unguaranteed, naming none. `decode` is the context the
code is decoded under, `ctx` with what the selections its inline blocks state add (`mirl.target.head`), and a row's
timing is never asked under it, so nothing a block adds lifts a row. `gated` names the atoms of those that gate
timing, as a row's gate may need an atom or exclude it: code that holds is held again with them in the selection, so
a block's atom can refuse code and never clear it

| Parameter | |
| :--- | :--- |
| `a` | the allocator |
| `code` | the encoded code |
| `ctx` | the context the function runs under |
| `decode` | the context the code is decoded under |
| `gated` | the atoms of the code's own selections that gate timing |
| `build` | the build's context |
| `secrets` | the secrets |
| `public` | the declassify points |
| `calls` | the model of each callee |
| `results` | what the declaration states public of the function's results |
| `mode` | the function's constant-time requirement |
| **returns** | the answer, or why the walk had no storage |

### missing

```mach
pub fun missing(set: *masc.core.set.Set, n: Needs, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the features that guarantee the modes of `n` of `set`, spelled onto `out` apart by a comma, nothing for none

### fresh

```mach
pub fun fresh(a: *std.allocator.Allocator, m: *Module, l: *Layout, f: Function) res[opt[Stale], std.allocator.Error]
```

the refusal of function `f` of `m`, laid out by `l`, when its own frame reads a slot no store of it reaches first,
which its walk would take as public, naming the slot's alloca, none when it reads none. the one rule of every
target's constant-time path, which the stale rule's row runs where each family's body is final (`mirl.ct.fresh`)

### location

```mach
pub fun location(m: *Module, f: Function) opt[Location]
```

the source location a record of function `f` of `m` as a whole points at: the first location its body states, its
blocks and their instructions taken in order, none when it states none, as the module's debug records state no
location of a function itself

### refused

```mach
pub fun refused(f: Function, at: Where, r: masc.core.ct.Refusal, l: opt[Location]) Refused
```

the refusal of a function at `at` with masc's record `r`, at the source location `l`

### spell

```mach
pub fun spell(r: *masc.core.ct.Refusal, out: *std.collections.vector.Vector[u8]) err[std.allocator.Error]
```

the one wording of `r` spelled onto `out`, with what of a condition its context lacked

