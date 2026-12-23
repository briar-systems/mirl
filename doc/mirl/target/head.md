[mirl](../README.md) / [target](README.md) / **head**

# mirl.target.head

the selection an inline assembly block states, read over the context of the
function it stands in

a block's head is masc's own spelling of a selection of the set
(`mirl.ir.assembly.Assembly.selection`), read by masc and never by mirl. it
only adds: a block is read under its function's context with the head's
extensions added, closed over their implications, so what the function holds
stays admitted and a row past both is refused. a head that adds nothing reads
the block under the function's own context, and one that states a value of a
state axis the function does not run at is refused, as a block cannot change
what the code around it was made for. every family reads a head here, once
for each distinct head over each context, and what it made lives as long as
the blocks read under it.

what a head adds is rows and never a timing promise. a row's timing class is
read under the context the walk is given for timing, which the function's
alone makes (`mirl.ct.check`), so a head can't lift a row. the code of a
function with such a block holds rows its function's context does not admit,
so the walk decodes it under a context of its own (`Reading`), its function's
with what every head of it adds. an atom a head adds may gate timing
(`gates_timing`) by being held or by being absent, so `Reading.gated` names
those, and the walk holds the code under them as well, which can only refuse
more.

Source: [`src/target/head.mach`](../../../src/target/head.mach)

Uses types from [`mirl.target.basis`](basis.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a block's head was not read |
| [`Head`](#head) | `rec` | one head read over one context |
| [`Heads`](#heads) | `rec` | every head one compilation read, each held until the compilation is done, as masc's blocks and builder keep the contexts they were read and written under |
| [`Reading`](#reading) | `rec` | how a walk reads the code of one function |

| Functions | |
| :--- | :--- |
| [`fact`](#fact) | the fact a head was not read on, for diagnostics |
| [`init`](#init) | an empty set of heads, each later read taken from `a` |
| [`dnit`](#dnit) | give back every head held |
| [`of`](#of) | the head `spelling` read over `ctx`, the context of a function of target `t` |
| [`finish`](#finish) | give back what a reading holds |
| [`read`](#read) | `r` made how a walk reads the code of a function of body `b` and context `ctx`, every head in its blocks read through `h` |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:   std.allocator.Error;
    spelled: str;
    stated;
    opened: mirl.target.basis.Error;
}
```

why a block's head was not read

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `spelled` | `str` | masc refused the spelling, in its words |
| `stated` |  | it states a value of a state axis its function does not run at |
| `opened` | `mirl.target.basis.Error` | what it adds was not opened over the function's context |

### Head

```mach
pub rec Head {
    spelling: View;
    over:     *masc.core.state.Context;
    context:  *masc.core.state.Context;
    added:    Slice[masc.core.requirement.Id];
    gated:    Slice[masc.core.requirement.Id];
    widened:  Widened;
}
```

one head read over one context

| Field | Type | |
| :--- | :--- | :--- |
| `spelling` | `View` | the head, in storage of its own |
| `over` | `*masc.core.state.Context` | the context it was read over |
| `context` | `*masc.core.state.Context` | the context a block under it is read and encoded under, `over` where it adds nothing |
| `added` | `Slice[masc.core.requirement.Id]` | the atoms `context` holds past `over` |
| `gated` | `Slice[masc.core.requirement.Id]` | those of them that gate timing in the set |
| `widened` | `Widened` | what `context` stands in where it adds something |

### Heads

```mach
pub rec Heads {
    a:    *std.allocator.Allocator;
    held: std.collections.vector.Vector[*Head];
}
```

every head one compilation read, each held until the compilation is done, as
masc's blocks and builder keep the contexts they were read and written under

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator each is taken from |
| `held` | `std.collections.vector.Vector[*Head]` | each head, at an address of its own |

### Reading

```mach
pub rec Reading {
    context: *masc.core.state.Context;
    gated:   masc.core.requirement.Ids;
    widened: Widened;
    ids:     std.collections.vector.Vector[masc.core.requirement.Id];
    held:    std.collections.vector.Vector[masc.core.requirement.Id];
}
```

how a walk reads the code of one function

| Field | Type | |
| :--- | :--- | :--- |
| `context` | `*masc.core.state.Context` | the context it decodes under, the function's where no head adds anything |
| `gated` | `masc.core.requirement.Ids` | the atoms past the function's its heads add that gate timing, each a head states |
| `widened` | `Widened` | what `context` stands in where the function's heads add something |
| `ids` | `std.collections.vector.Vector[masc.core.requirement.Id]` | the atoms they add |
| `held` | `std.collections.vector.Vector[masc.core.requirement.Id]` | the storage of `gated` |

## Functions

### fact

```mach
pub fun fact(r: Error) str
```

the fact a head was not read on, for diagnostics

### init

```mach
pub fun init(a: *std.allocator.Allocator) Heads
```

an empty set of heads, each later read taken from `a`

| Parameter | |
| :--- | :--- |
| `a` | the allocator every head and its storage is taken from |
| **returns** | the heads, given back with `dnit` |

### dnit

```mach
pub fun dnit(h: *Heads)
```

give back every head held

### of

```mach
pub fun of(h: *Heads, t: *Target, ctx: *masc.core.state.Context, spelling: View) res[*Head, Error]
```

the head `spelling` read over `ctx`, the context of a function of target `t`

| Parameter | |
| :--- | :--- |
| **returns** | the head, held by `h`, or why it was not read |

### finish

```mach
pub fun finish(r: *Reading, over: *masc.core.state.Context)
```

give back what a reading holds

### read

```mach
pub fun read(r: *Reading, h: *Heads, t: *Target, b: *Body, ctx: *masc.core.state.Context) err[Error]
```

`r` made how a walk reads the code of a function of body `b` and context
`ctx`, every head in its blocks read through `h`

| Parameter | |
| :--- | :--- |
| `r` | where it is made, given back with `finish`, with `ctx`, whatever this answers |
| **returns** | ok, or why not, as heads two blocks of the function state that no one context holds |

