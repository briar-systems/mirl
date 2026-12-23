[mirl](../README.md) / [target](README.md) / **widening**

# mirl.target.widening

the selection each function of one module is compiled under

a function may name extensions past the build's (`#[extensions]`), and its
code is then legalised, selected and allocated under the build's selection
widened by them, never past it for a function that names none. the module
compile owns one table per module, made before the schedule runs: each
distinct set of names a function with a body states is opened once, as a
basis of its own (`mirl.target.basis.widen_basis`), in the order of the
first function naming it, and every function names the basis it stands on.
the schedule reads a function's basis through it, so a legalisation that
asks what the build holds or computes asks it of the function's selection,
and the back end compiles each function under the same one. a pass that
names an extension for a function, as the timing switch does for the
extension its switch needs, scopes the function again here, so the table
stays the one place a function's selection is read. a family whose back end
compiles a function past the build's judges each basis the table opens as
it judged the build's, so the verdict a legalisation reads of a function's
basis is that basis's own (`Judge`). a family whose back end compiles no
function past the build's opens none, and every function then stands on
the build's basis.

Source: [`src/target/widening.mach`](../../../src/target/widening.mach)

Uses types from [`mirl.machine.select.served`](../machine/select/served.md), [`mirl.target.basis`](basis.md).

| Type | | |
| :--- | :--- | :--- |
| [`Judge`](#judge) | `def` | judge a basis the table opened for the family's back end, keeping the verdict it reads of the basis on it, as the family judged the build's |
| [`Unopened`](#unopened) | `tag` | why a function's extensions were not opened |
| [`Unwidened`](#unwidened) | `rec` | a function whose extensions were not opened |
| [`Widenings`](#widenings) | `rec` | the selection each function of a module stands on |

| Functions | |
| :--- | :--- |
| [`init`](#init) | the table of a module, every function with a body and extensions past the build's scoped, in place of `w` |
| [`scope`](#scope) | scope function `f` of `m` by the extensions it names now, opening its set and judging it where no basis of the table holds it, as `init` scopes each, a pass that names an extension for `f` scopes it again and a pass that adds `f` scopes it first |
| [`of`](#of) | the basis function `f` stands on: its set's, or the build's |
| [`index_of`](#index_of) | the index in `bases` of the set function `f` stands on, BUILD_WIDE for the build's |
| [`dnit`](#dnit) | give back every basis the table opened and its per function table |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BUILD_WIDE` | `u32` | `0xffffffff` | no set past the build's, a function on the build's basis |

## Types

### Judge

```mach
pub def Judge: fun(*std.allocator.Allocator, *Basis) err[mirl.machine.select.served.Error]
```

judge a basis the table opened for the family's back end, keeping the
verdict it reads of the basis on it, as the family judged the build's

### Unopened

```mach
pub tag Unopened: u8 {
    opened: mirl.target.basis.Error;
    judged: mirl.machine.select.served.Error;
}
```

why a function's extensions were not opened

| Case | Payload | |
| :--- | :--- | :--- |
| `opened` | `mirl.target.basis.Error` | the widened basis did not open |
| `judged` | `mirl.machine.select.served.Error` | the family refused the widened basis |

### Unwidened

```mach
pub rec Unwidened {
    function: Function;
    error:    Unopened;
}
```

a function whose extensions were not opened

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `error` | `Unopened` | why |

### Widenings

```mach
pub rec Widenings {
    a:      *std.allocator.Allocator;
    build:  opt[*Basis];
    judge:  opt[Judge];
    bases:  std.collections.vector.Vector[*Basis];
    scopes: std.collections.vector.Vector[u32];
}
```

the selection each function of a module stands on

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator the bases take |
| `build` | `opt[*Basis]` | the build's basis, none for a build with none, where no function widens |
| `judge` | `opt[Judge]` | the family's judge of a basis it opens, none where its back end compiles no function past the build's |
| `bases` | `std.collections.vector.Vector[*Basis]` | each distinct set of extensions a function names past the build's, opened |
| `scopes` | `std.collections.vector.Vector[u32]` | per function of the module, the index of its basis in `bases`, BUILD_WIDE for the build's |

## Functions

### init

```mach
pub fun init(w: *Widenings, a: *std.allocator.Allocator, build: opt[*Basis], judge: opt[Judge], m: *Module) err[Unwidened]
```

the table of a module, every function with a body and extensions past the
build's scoped, in place of `w`

| Parameter | |
| :--- | :--- |
| `w` | where it is made, released by `dnit` |
| `a` | the allocator its storage comes from |
| `build` | the build's basis, none for a build with none |
| `judge` | the family's judge of a basis it opens, none where its back end compiles no function past the build's |
| `m` | the module |
| **returns** | ok, or the first function whose extensions were not opened, with what `dnit` gives back |

### scope

```mach
pub fun scope(w: *Widenings, m: *Module, f: Function) err[Unwidened]
```

scope function `f` of `m` by the extensions it names now, opening its set
and judging it where no basis of the table holds it, as `init` scopes each,
a pass that names an extension for `f` scopes it again and a pass that adds
`f` scopes it first

### of

```mach
pub fun of(w: *Widenings, f: Function) opt[*Basis]
```

the basis function `f` stands on: its set's, or the build's

### index_of

```mach
pub fun index_of(w: *Widenings, f: Function) u32
```

the index in `bases` of the set function `f` stands on, BUILD_WIDE for the build's

### dnit

```mach
pub fun dnit(w: *Widenings)
```

give back every basis the table opened and its per function table

