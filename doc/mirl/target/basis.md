[mirl](../README.md) / [target](README.md) / **basis**

# mirl.target.basis

the basis a build stands on: masc's instruction set for a target's
architecture and the extensions selected from it once, the baseline and
the ones a build adds, under a context that admits the baseline

Source: [`src/target/basis.mach`](../../../src/target/basis.mach)

Uses types from [`mirl.ir.form`](../ir/form.md), [`mirl.ir.type.format`](../ir/type/format.md), [`mirl.target.abi.call`](abi/call.md), [`mirl.target.abi.convention`](abi/convention.md).

| Type | | |
| :--- | :--- | :--- |
| [`Basis`](#basis) | `rec` | the instruction set, selection and context a build stands on, made in place, as the context points at the selection and the view |
| [`Judged`](#judged) | `tag` | what a constant-time function takes lane by lane under a selection, where the unit's code is not timed relative to the lanes taken one by one under a set of timing modes the function's code is read under (`mirl.machine.select.served`) |
| [`Holding`](#holding) | `rec` | a lane type a unit holds |
| [`Lanewise`](#lanewise) | `rec` | what a constant-time function of each reading takes lane by lane |
| [`Ordered`](#ordered) | `rec` | the shuffles of a row that one rule depending on no value takes, as the rule states them (`mirl.machine.select.rule.Rule.order`) |
| [`Error`](#error) | `tag` | why a target's build was not opened |
| [`Widened`](#widened) | `rec` | a build's selection widened by the extensions one function names past it, and the context the widened selection opens, made in place, as the context points at the selection and the view |

| Functions | |
| :--- | :--- |
| [`fact`](#fact) | the fact a build was not opened on, for diagnostics |
| [`set_of`](#set_of) | masc's instruction set for a target's architecture, whose catalog names the extensions a selection for it holds |
| [`extension_name`](#extension_name) | the name the instruction set of a target's architecture gives the extension of handle `id`, as a build's added names spell it |
| [`choose`](#choose) | select a target's baseline and the extensions a build adds on top of it, and open the context the selection stands under, which must admit the baseline |
| [`dnit`](#dnit) | give back a basis's storage |
| [`widen_context`](#widen_context) | widen the selection a build's context stands under by the extensions a function names, as `widen` does the basis that opened the context, for a reader that holds the context and the target but not the basis |
| [`widen_atoms`](#widen_atoms) | widen the selection `ctx` holds by the atoms `ids`, as `widen_context` does by names, for a reader that holds atoms of the set |
| [`widen_basis`](#widen_basis) | a build's basis widened by the extensions one function names past it, made in place of `out`, so a reader of a basis reads the function's selection as it reads the build's |
| [`narrow`](#narrow) | give back a widened selection's storage |
| [`meets`](#meets) | whether a capability's condition holds for a build: always, or when the context the build's basis opened admits its requirement, read by `admits` |
| [`converts`](#converts) | whether a build widens a lowered format to another, or narrows the other to it, by an instruction, as the target's row of the lowered one states, see `capability.Conversions` |
| [`computes_form`](#computes_form) | whether a build computes a match of a named form on scalars as one, as its target's row of the form states: the row lists the width of the root's first result, the build meets its condition and every interior part is sole (`mirl.ir.form.sole`) |
| [`offers`](#offers) | whether a target does what an offer states for a build: never where it offers none, and where the build meets its condition otherwise |
| [`selection_digest`](#selection_digest) | a digest of the build's closed selection, the instructions code selected for it may use: the instruction set part of a merged definition's identity (mink.model.merged), so copies selected for different extension sets are told apart |
| [`context_of`](#context_of) | the context a build's basis opened, none when the build has none |
| [`admits`](#admits) | whether a capability's condition holds under a context a build's selection opened, through masc's `state.admits`, as `meets` reads it of the basis that holds the context |
| [`variable`](#variable) | whether a build carries a variable pointer: one merged where paths join, selected, a call's result or held in memory |
| [`held`](#held) | the row of a format a build computes in natively: the target's row of it whose condition the build meets |
| [`nans_of`](#nans_of) | the nan the operations of a format a build holds return: the rule of the mode that governs it where the build sets one, and the row's elsewhere |
| [`rounds_of`](#rounds_of) | how a result of a format a build holds is rounded, read as `nans_of` reads its nan |
| [`flushes_of`](#flushes_of) | whether a subnormal value of a format a build holds may be zero to an operation or from one, read as `nans_of` reads its nan |
| [`nans`](#nans) | the nan a build's float operations in a format return: the rule of the row it holds the format under, or where it holds none and the target lowers the format, the rule its lowering gives |
| [`through`](#through) | the format a build computes a lowered format's operations in: the narrowest format it holds that `computes` them, where the one rounding of the narrowing gives the correctly rounded narrow result, see `mirl.legal.half` |
| [`binary`](#binary) | the binary encoding of a format that rounds to nearest even, none otherwise |
| [`precision`](#precision) | the precision of a binary format, its significand bits and the implicit one |
| [`emax`](#emax) | the largest exponent of a finite value |
| [`emin`](#emin) | the exponent of the least normal value |
| [`contains`](#contains) | whether a format holds every value of another, its subnormals included |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `opt[*Basis]` | `opt[*Basis].none{...}` | no selection, as a run reads where no family opened a build |

## Types

### Basis

```mach
pub rec Basis {
    target:    *Target;
    set:       *masc.core.set.Set;
    arch:      *masc.core.set.Arch;
    selection: masc.core.extension.Selection;
    view:      masc.core.register.Available;
    context:   masc.core.state.Context;
    lanewise:  std.collections.vector.Vector[Lanewise];
    ordered:   std.collections.vector.Vector[Ordered];
}
```

the instruction set, selection and context a build stands on, made in
place, as the context points at the selection and the view

| Field | Type | |
| :--- | :--- | :--- |
| `target` | `*Target` | the target it was selected for |
| `set` | `*masc.core.set.Set` | masc's instruction set for the architecture |
| `arch` | `*masc.core.set.Arch` | the set's row of the target's architecture |
| `selection` | `masc.core.extension.Selection` | the baseline's atoms and the extensions added, closed over their implications |
| `view` | `masc.core.register.Available` | the set's registers the context admits |
| `context` | `masc.core.state.Context` | the selection under the architecture's state, which every reader of the set takes |
| `lanewise` | `std.collections.vector.Vector[Lanewise]` | what a constant-time function takes lane by lane under this selection, as the family's check of its table judged it, empty until it has |
| `ordered` | `std.collections.vector.Vector[Ordered]` | the shuffles a constant-time function takes by a rule that depends on no value, for each row of a shuffle some rule of which depends on one, judged with `lanewise` |

### Judged

```mach
pub tag Judged: u8 {
    lanes:   Holding;
    row:     *Operation;
    untimed: *Operation;
}
```

what a constant-time function takes lane by lane under a selection, where
the unit's code is not timed relative to the lanes taken one by one under a
set of timing modes the function's code is read under
(`mirl.machine.select.served`)

| Case | Payload | |
| :--- | :--- | :--- |
| `lanes` | `Holding` | every vector of a lane type a unit holds, as the unit's loads, stores and moves of one are not |
| `row` | `*Operation` | the operation of a row of a unit, as no rule serving it is |
| `untimed` | `*Operation` | the operation of a row of a unit some rule serving which depends on a value under the modes, relative to the lanes or not, which a pass that forms the operation where the function's code held none reads (`mirl.target.vector.untimed`): selection may take any rule whose guard holds, so only every rule's quiet holds of what it takes. the lane-by-lane verdict does not read it |

### Holding

```mach
pub rec Holding {
    unit: *Unit;
    lane: LaneType;
}
```

a lane type a unit holds

| Field | Type | |
| :--- | :--- | :--- |
| `unit` | `*Unit` | the unit |
| `lane` | `LaneType` | the lane type |

### Lanewise

```mach
pub rec Lanewise {
    judged: Judged;
    soft:   bool;
    hard:   bool;
}
```

what a constant-time function of each reading takes lane by lane

| Field | Type | |
| :--- | :--- | :--- |
| `judged` | `Judged` | what it is |
| `soft` | `bool` | a soft function takes it lane by lane |
| `hard` | `bool` | a hard function takes it lane by lane |

### Ordered

```mach
pub rec Ordered {
    row:   *Operation;
    order: Order;
    lanes: u32;
    soft:  bool;
    hard:  bool;
}
```

the shuffles of a row that one rule depending on no value takes, as the rule states them
(`mirl.machine.select.rule.Rule.order`)

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*Operation` | the row, a shuffle's |
| `order` | `Order` | the shuffles, nil for every one the rule's registers hold |
| `lanes` | `u32` | the most lanes of an operand or a result the rule's registers hold |
| `soft` | `bool` | the rule depends on no value under any modes a soft function's code is read under |
| `hard` | `bool` | the same for a hard function's |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    set;
    baseline;
    extensions: masc.core.extension.Error;
    admitted;
    unknown:    str;
    named:      View;
    state:      masc.core.state.Error;
    convention: mirl.target.abi.call.Error;
    unresolved: mirl.target.abi.convention.Error;
    unstated;
    entered: str;
}
```

why a target's build was not opened

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `set` |  | masc serves the architecture with no instruction set |
| `baseline` |  | the target states no baseline |
| `extensions` | `masc.core.extension.Error` | masc refused the baseline's request or the closed selection |
| `admitted` |  | the context the selection opens does not admit the baseline, as an added extension the baseline rules out |
| `unknown` | `str` | a requested extension or level the instruction set does not know, by name |
| `named` | `View` | an extension a function names past the build's that the instruction set does not know, by name |
| `state` | `masc.core.state.Error` | the selection states the set's state axes wrongly, or the registers of the context were not viewed |
| `convention` | `mirl.target.abi.call.Error` | the target's convention was not found |
| `unresolved` | `mirl.target.abi.convention.Error` | the convention did not resolve through the context |
| `unstated` |  | a condition read against the selection is unstated, or names an atom past the set's catalog and state values |
| `entered` | `str` | a processor state the target's host establishes at entry that is no value of an axis of the instruction set, by its spelling |

### Widened

```mach
pub rec Widened {
    selection: masc.core.extension.Selection;
    view:      masc.core.register.Available;
    context:   masc.core.state.Context;
}
```

a build's selection widened by the extensions one function names past it,
and the context the widened selection opens, made in place, as the context
points at the selection and the view. it only adds to the build's
selection, so its context views the build's register file under the same
axes

| Field | Type | |
| :--- | :--- | :--- |
| `selection` | `masc.core.extension.Selection` | the build's selection with the named extensions added, closed over their implications |
| `view` | `masc.core.register.Available` | the set's registers the context admits |
| `context` | `masc.core.state.Context` | the widened selection under the architecture's state |

## Functions

### fact

```mach
pub fun fact(e: Error) str
```

the fact a build was not opened on, for diagnostics

### set_of

```mach
pub fun set_of(t: *Target) res[*masc.core.set.Set, Error]
```

masc's instruction set for a target's architecture, whose catalog names the
extensions a selection for it holds

| Parameter | |
| :--- | :--- |
| `t` | the target |
| **returns** | the set, or why there is none: masc serves the architecture with no instruction set |

### extension_name

```mach
pub fun extension_name(t: *Target, id: masc.core.requirement.Id) res[str, Error]
```

the name the instruction set of a target's architecture gives the extension
of handle `id`, as a build's added names spell it

| Parameter | |
| :--- | :--- |
| **returns** | the name, or why there is none: the target's set was not found, or `id` is past its catalog |

### choose

```mach
pub fun choose(b: *Basis, a: *std.allocator.Allocator, t: *Target, added: Slice[str]) err[Error]
```

select a target's baseline and the extensions a build adds on top of it,
and open the context the selection stands under, which must admit the
baseline

| Parameter | |
| :--- | :--- |
| `b` | where it is made, released by `dnit` |
| `a` | the allocator its storage comes from |
| `t` | the target |
| `added` | extension and level names to add to the baseline, as the instruction set names them |
| **returns** | ok, or why it was not made, leaving nothing to drop |

### dnit

```mach
pub fun dnit(b: *Basis)
```

give back a basis's storage

### widen_context

```mach
pub fun widen_context(w: *Widened, a: *std.allocator.Allocator, t: *Target, ctx: *masc.core.state.Context, names: Slice[View]) err[Error]
```

widen the selection a build's context stands under by the extensions a
function names, as `widen` does the basis that opened the context, for a
reader that holds the context and the target but not the basis

| Parameter | |
| :--- | :--- |
| `w` | where it is made, released by `narrow` |
| `a` | the allocator its storage comes from |
| `t` | the target the build was opened for |
| `ctx` | the context the build's basis opened |
| `names` | the extension names, as the instruction set names them |
| **returns** | ok, or why it was not made, leaving nothing to narrow: the target's set or its architecture's row was not found, or as `widen` |

### widen_atoms

```mach
pub fun widen_atoms(w: *Widened, a: *std.allocator.Allocator, t: *Target, ctx: *masc.core.state.Context, ids: masc.core.requirement.Ids) err[Error]
```

widen the selection `ctx` holds by the atoms `ids`, as `widen_context` does by
names, for a reader that holds atoms of the set

| Parameter | |
| :--- | :--- |
| **returns** | ok, or why it was not made, leaving nothing to narrow, as `widen_context` |

### widen_basis

```mach
pub fun widen_basis(out: *Basis, a: *std.allocator.Allocator, b: *Basis, names: Slice[View]) err[Error]
```

a build's basis widened by the extensions one function names past it, made
in place of `out`, so a reader of a basis reads the function's selection as
it reads the build's. `dnit` gives it back

| Parameter | |
| :--- | :--- |
| `out` | where it is made |
| `a` | the allocator its storage comes from |
| `b` | the build's basis |
| `names` | the extension names, as the instruction set names them |
| **returns** | ok, or why it was not made, leaving nothing to give back |

### narrow

```mach
pub fun narrow(w: *Widened)
```

give back a widened selection's storage

### meets

```mach
pub fun meets(b: opt[*Basis], c: Condition) res[bool, Error]
```

whether a capability's condition holds for a build: always, or when the
context the build's basis opened admits its requirement, read by `admits`.
with no basis there is no context, so only an unconditional one holds

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the condition |
| **returns** | whether it holds, or why it could not be read: it is unstated, or it names an atom past the basis's catalog and state values |

### converts

```mach
pub fun converts(b: opt[*Basis], c: *Capabilities, lowered: Format, other: Format, widens: bool) res[bool, Error]
```

whether a build widens a lowered format to another, or narrows the other to it, by an instruction, as the target's
row of the lowered one states, see `capability.Conversions`

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the target's declarations |
| `lowered` | the lowered format |
| `other` | the format it converts it to or from |
| `widens` | whether the widening is asked for, the narrowing otherwise |
| **returns** | whether it does, or why the row's condition could not be read |

### computes_form

```mach
pub fun computes_form(b: opt[*Basis], c: *Capabilities, body: *Body, mt: *mirl.ir.form.Matched, f: mirl.ir.form.Form, width: u32) res[bool, Error]
```

whether a build computes a match of a named form on scalars as one, as its target's row of the form states: the
row lists the width of the root's first result, the build meets its condition and every interior part is sole
(`mirl.ir.form.sole`)

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the target's declarations |
| `body` | the body of the match |
| `mt` | the match |
| `f` | its form |
| `width` | the width of the root's first result |
| **returns** | whether it does, or why the row's condition could not be read |

### offers

```mach
pub fun offers(b: opt[*Basis], o: Offered) res[bool, Error]
```

whether a target does what an offer states for a build: never where it
offers none, and where the build meets its condition otherwise

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `o` | the offer |
| **returns** | whether it does, or why it could not be read |

### selection_digest

```mach
pub fun selection_digest(b: opt[*Basis]) u16
```

a digest of the build's closed selection, the instructions code selected
for it may use: the instruction set part of a merged definition's identity
(mink.model.merged), so copies selected for different extension sets are
told apart. zero for a build with no basis, whose code no selection shapes

### context_of

```mach
pub fun context_of(b: opt[*Basis]) opt[*masc.core.state.Context]
```

the context a build's basis opened, none when the build has none

### admits

```mach
pub fun admits(ctx: opt[*masc.core.state.Context], c: Condition) res[bool, Error]
```

whether a capability's condition holds under a context a build's selection
opened, through masc's `state.admits`, as `meets` reads it of the basis that
holds the context

| Parameter | |
| :--- | :--- |
| `ctx` | the context, none when the build has none, where only an unconditional condition holds |
| `c` | the condition |
| **returns** | whether it holds, or why it could not be read: it is unstated, or it names an atom past the context's catalog and state values |

### variable

```mach
pub fun variable(b: opt[*Basis], c: *Capabilities) res[bool, Error]
```

whether a build carries a variable pointer: one merged where paths join,
selected, a call's result or held in memory. physical addressing carries
one always, and logical addressing where the build meets its `variable`
condition, as SPIR-V's VariablePointers

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the target's declarations |
| **returns** | whether it carries one, or why the condition could not be read |

### held

```mach
pub fun held(b: opt[*Basis], c: *Capabilities, f: Format) res[opt[*Held], Error]
```

the row of a format a build computes in natively: the target's row of it
whose condition the build meets. the rows of one format hold under disjoint
conditions, so a build meets at most one

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the target's declarations |
| `f` | the format |
| **returns** | the row, none when the target states none or the build meets the condition of none, or why a condition could not be read |

### nans_of

```mach
pub fun nans_of(b: opt[*Basis], h: *Held) res[Nans, Error]
```

the nan the operations of a format a build holds return: the rule of the mode that
governs it where the build sets one, and the row's elsewhere

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `h` | the row the build holds the format under |
| **returns** | the rule, or why a mode's condition could not be read |

### rounds_of

```mach
pub fun rounds_of(b: opt[*Basis], h: *Held) res[Rounds, Error]
```

how a result of a format a build holds is rounded, read as `nans_of` reads its nan

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `h` | the row the build holds the format under |
| **returns** | the rounding, or why a mode's condition could not be read |

### flushes_of

```mach
pub fun flushes_of(b: opt[*Basis], h: *Held) res[bool, Error]
```

whether a subnormal value of a format a build holds may be zero to an operation or from one, read as `nans_of` reads
its nan

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `h` | the row the build holds the format under |
| **returns** | whether it may, or why a mode's condition could not be read |

### nans

```mach
pub fun nans(b: opt[*Basis], c: *Capabilities, f: Format) res[Nans, Error]
```

the nan a build's float operations in a format return: the rule of the row
it holds the format under, or where it holds none and the target lowers the
format, the rule its lowering gives. an operation widened through a held
format gives that format's rule carried through the row's narrowing, and one
no held format admits gives the rule of the row's helpers. the basic
operations and the fused multiply-add may compute differently, so the rule
is theirs where the two agree, the fused one's order of operands read from
the fused one, and unspecified where they do not. unstated where the target
does not compute the format at all

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the target's declarations |
| `f` | the format |
| **returns** | the rule, or why a row's condition could not be read |

### through

```mach
pub fun through(b: opt[*Basis], c: *Capabilities, f: Format, fused: bool) res[opt[Format], Error]
```

the format a build computes a lowered format's operations in: the narrowest
format it holds that `computes` them, where the one rounding of the narrowing
gives the correctly rounded narrow result, see `mirl.legal.half`

| Parameter | |
| :--- | :--- |
| `b` | the build's basis, none when the build has none |
| `c` | the target's declarations |
| `f` | the narrow format |
| `fused` | whether the operation is a fused multiply-add |
| **returns** | the format, none where the format is no binary encoding rounding to nearest even or no held format admits it, or why a row's condition could not be read |

### binary

```mach
pub fun binary(f: Format) opt[mirl.ir.type.format.Binary]
```

the binary encoding of a format that rounds to nearest even, none otherwise

### precision

```mach
pub fun precision(b: mirl.ir.type.format.Binary) u32
```

the precision of a binary format, its significand bits and the implicit one

### emax

```mach
pub fun emax(b: mirl.ir.type.format.Binary) i64
```

the largest exponent of a finite value

### emin

```mach
pub fun emin(b: mirl.ir.type.format.Binary) i64
```

the exponent of the least normal value

### contains

```mach
pub fun contains(w: mirl.ir.type.format.Binary, n: mirl.ir.type.format.Binary) bool
```

whether a format holds every value of another, its subnormals included

