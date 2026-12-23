[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **call**

# mirl.target.abi.call

the classification of a call site, the one caller of a convention's
classifiers

Source: [`src/target/abi/call.mach`](../../../../src/target/abi/call.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.target.abi.describe`](describe.md), [`mirl.target.abi.piece`](piece.md).

| Type | | |
| :--- | :--- | :--- |
| [`Aggregates`](#aggregates) | `tag` | how a call's language passes aggregates by value |
| [`Statement`](#statement) | `rec` | what a call states about its own language |
| [`Subject`](#subject) | `rec` | a parameter or result of a signature |
| [`Refused`](#refused) | `rec` | a value or a call a convention's classifier refused |
| [`Error`](#error) | `tag` | why a call was not classified |
| [`Described`](#described) | `rec` | the type view of every type described so far over one layout, each type described once and read by every classification that names it |

| Functions | |
| :--- | :--- |
| [`subject`](#subject-1) | the parameter or result of the signature a refusal is about, none for one about the call as a whole |
| [`conventions`](#conventions) | the conventions a target's calls are made under |
| [`of`](#of) | the default convention a target's calls are made under |
| [`tail`](#tail) | whether a call of an assignment may be made as a tail call under the row it was classified through, the one caller of a row's tail rule |
| [`tail_admits`](#tail_admits) | whether a call of an assignment, classified through row `callee`, may leave a function defined under row `caller` as a jump: the callee's tail rule holds of it, the callee keeps every register `caller` trusts a callee to keep and leaves alone each it reserves, the two frame a call alike, and neither row hands a call a leading argument |
| [`tail_through`](#tail_through) | whether a function defined under row `caller` may leave by a jump through a register, as a tail call through one: windows' x64 unwinder reads an epilogue by its shape and takes for its last instruction only a return or a jump of a subset that holds none through a register (x64 prolog and epilog, "epilog code") |
| [`described`](#described-1) | no type described yet |
| [`forget`](#forget) | give back the storage of every type described |
| [`classify`](#classify) | classify a call site, its types described for it alone |
| [`classify_in`](#classify_in) | classify a call site, reading its types from the views described over the layout so far and describing the rest into them |
| [`row_of`](#row_of) | the row of target `t` a function type's convention `name` picks, none where the target states no row of it |
| [`reach`](#reach) | the most bytes one value travels in registers under the row of target `t` that `name` picks (`own.reach`), 0 where the target states no such row or the row no reach |
| [`owed`](#owed) | how many registers a function under the row `caller` names keeps that a callee under the row `callee` names may change, each of which the caller saves and restores around such a call: none where the rows keep the same, and a windows x64 function calling one of mach's own row owes rsi, rdi and xmm6 to xmm15 |
| [`interchangeable`](#interchangeable) | whether a call made through `entered` under row `caller` reaches a function defined as `own` under row `callee` as it would one defined as `entered`, with no code between: every argument and result travels in the same pieces, no result travels by reference, the callee keeps every register the caller's row trusts a callee to keep and leaves alone each it reserves, and the two frames agree on what a call hands over |

---

## Types

### Aggregates

```mach
pub tag Aggregates: u8 {
    unstated;
    platform;
    reference;
}
```

how a call's language passes aggregates by value

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | not stated, which classification refuses |
| `platform` |  | as the convention's c rules place them |
| `reference` |  | each by reference to a copy the caller makes and owns |

### Statement

```mach
pub rec Statement {
    aggregates: Aggregates;
    named:      Named;
}
```

what a call states about its own language

| Field | Type | |
| :--- | :--- | :--- |
| `aggregates` | `Aggregates` | how it passes aggregates by value |
| `named` | `Named` | how many of its arguments are named |

### Subject

```mach
pub rec Subject {
    result: bool;
    index:  u32;
}
```

a parameter or result of a signature

| Field | Type | |
| :--- | :--- | :--- |
| `result` | `bool` | whether it is a result, a parameter otherwise |
| `index` | `u32` | its position among the parameters or among the results |

### Refused

```mach
pub rec Refused {
    why:     mirl.target.abi.piece.Error;
    subject: opt[Subject];
}
```

a value or a call a convention's classifier refused

| Field | Type | |
| :--- | :--- | :--- |
| `why` | `mirl.target.abi.piece.Error` | the classifier's refusal |
| `subject` | `opt[Subject]` | the parameter or result it is about, none where it is about the call as a whole |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    unstated;
    uncarried;
    statement;
    signature: mirl.ir.type.table.Kind;
    named:     u32;
    variadic;
    describe:   mirl.target.abi.describe.Error;
    refused:    Refused;
    undeclared: Subject;
    leading;
}
```

why a call was not classified

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `unstated` |  | the target states no convention |
| `uncarried` |  | the target's convention has no row yet |
| `statement` |  | the call leaves its statement unstated |
| `signature` | `mirl.ir.type.table.Kind` | the type is not a function type, which is of this kind |
| `named` | `u32` | the call names more arguments than the signature has |
| `variadic` |  | the convention has no unnamed arguments |
| `describe` | `mirl.target.abi.describe.Error` | a value's type was not described |
| `refused` | `Refused` | the convention refused the call |
| `undeclared` | `Subject` | the convention fills a piece of this parameter or result as the call declares, and the signature states no extension for it |
| `leading` |  | the row takes a first argument in a register of its own, and the call passes none, or one wider than a word |

### Described

```mach
pub rec Described {
    view:  View;
    roots: std.collections.map.Map[u32, u32];
}
```

the type view of every type described so far over one layout, each type
described once and read by every classification that names it. a view is a
function of the type and the layout alone, and an interned type never
changes, so a type's nodes stand as long as the layout

| Field | Type | |
| :--- | :--- | :--- |
| `view` | `View` | the nodes of every type described |
| `roots` | `std.collections.map.Map[u32, u32]` | each described type's node |

## Functions

### subject

```mach
pub fun subject(e: Error) opt[Subject]
```

the parameter or result of the signature a refusal is about, none for one about the call as a whole

### conventions

```mach
pub fun conventions(t: *Target) res[Conventions, Error]
```

the conventions a target's calls are made under

### of

```mach
pub fun of(t: *Target) res[*Convention, Error]
```

the default convention a target's calls are made under

### tail

```mach
pub fun tail(r: *Resolved, asg: *Assignment) bool
```

whether a call of an assignment may be made as a tail call under the row
it was classified through, the one caller of a row's tail rule

### tail_admits

```mach
pub fun tail_admits(caller: *Resolved, callee: *Resolved, asg: *Assignment) bool
```

whether a call of an assignment, classified through row `callee`, may leave a function defined under row `caller`
as a jump: the callee's tail rule holds of it, the callee keeps every register `caller` trusts a callee to keep and
leaves alone each it reserves, the two frame a call alike, and neither row hands a call a leading argument

| Parameter | |
| :--- | :--- |
| `caller` | the row the function making the call is defined under |
| `callee` | the row the call is classified through |
| `asg` | the call's assignment |

### tail_through

```mach
pub fun tail_through(caller: *Resolved) bool
```

whether a function defined under row `caller` may leave by a jump through a register, as a tail call through one:
windows' x64 unwinder reads an epilogue by its shape and takes for its last instruction only a return or a jump of a
subset that holds none through a register (x64 prolog and epilog, "epilog code")

### described

```mach
pub fun described(a: *std.allocator.Allocator) Described
```

no type described yet

### forget

```mach
pub fun forget(d: *Described) err[std.allocator.Error]
```

give back the storage of every type described

### classify

```mach
pub fun classify(a: *std.allocator.Allocator, l: *Layout, r: *Resolved, signature: Type, statement: Statement) res[Assignment, Error]
```

classify a call site, its types described for it alone

| Parameter | |
| :--- | :--- |
| `a` | the allocator the assignment's storage comes from |
| `l` | the layout of the module the signature is in |
| `r` | the convention, resolved for the target |
| `signature` | the function type the call is made through |
| `statement` | what the call states about its language |
| **returns** | the assignment, owned by the caller and given back with `dnit`, or why the call was not classified |

### classify_in

```mach
pub fun classify_in(a: *std.allocator.Allocator, l: *Layout, d: *Described, r: *Resolved, signature: Type, statement: Statement) res[Assignment, Error]
```

classify a call site, reading its types from the views described over the
layout so far and describing the rest into them

| Parameter | |
| :--- | :--- |
| `d` | the types described over the layout |
| **returns** | as `classify` |

### row_of

```mach
pub fun row_of(t: *Target, name: opt[Calling]) opt[*Convention]
```

the row of target `t` a function type's convention `name` picks, none where the target states no row of it

### reach

```mach
pub fun reach(t: *Target, name: opt[Calling]) u64
```

the most bytes one value travels in registers under the row of target `t` that `name` picks (`own.reach`), 0
where the target states no such row or the row no reach

### owed

```mach
pub fun owed(t: *Target, caller: opt[Calling], callee: opt[Calling]) usize
```

how many registers a function under the row `caller` names keeps that a callee under the row `callee` names may
change, each of which the caller saves and restores around such a call: none where the rows keep the same, and a
windows x64 function calling one of mach's own row owes rsi, rdi and xmm6 to xmm15. 0 where either name picks no
row of target `t`

### interchangeable

```mach
pub fun interchangeable(a: *std.allocator.Allocator, l: *Layout, caller: *Resolved, callee: *Resolved, entered: Type, own: Type) res[bool, Error]
```

whether a call made through `entered` under row `caller` reaches a function defined as `own` under row `callee`
as it would one defined as `entered`, with no code between: every argument and result travels in the same pieces,
no result travels by reference, the callee keeps every register the caller's row trusts a callee to keep and
leaves alone each it reserves, and the two frames agree on what a call hands over

| Parameter | |
| :--- | :--- |
| `a` | the allocator the classifications borrow |
| `l` | the layout of the module both types are in |
| `caller` | the row a call through `entered` is made under |
| `callee` | the row a function of `own` is defined under |
| `entered` | the function type a call is made through |
| `own` | the function type the callee is defined with |

