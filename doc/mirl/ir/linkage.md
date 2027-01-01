[mirl](../README.md) / [ir](README.md) / **linkage**

# mirl.ir.linkage

linkage: how far a function or global is seen, stated by rows of mink's
symbol model, which owns them

Source: [`src/ir/linkage.mach`](../../../src/ir/linkage.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Linkage`](#linkage) | `rec` | how far a function or global is seen |
| [`Naming`](#naming) | `tag` | which code may name a symbol, widest first |

| Functions | |
| :--- | :--- |
| [`same_naming`](#same_naming) | whether two namings are one |
| [`naming`](#naming-1) | which code may name a symbol of linkage `l`: its stated naming, but unit for a symbol bound `local`, which no other object can name whatever it states |
| [`unit`](#unit) | whether only the symbol's own unit and the pieces of its offer name it |
| [`object_kept`](#object_kept) | whether a definition of linkage `l` serves only the references of its own object, so the object may drop it once none of them names it: a unit symbol, or a copy of a merged definition no image exports |
| [`copied`](#copied) | whether a definition of linkage `l` is a copy every object naming it holds one of: a merged definition (mink.model.merged) that no other object refers to this one's for |
| [`foreign`](#foreign) | whether code the front end did not make may name the symbol, so every reference of its must keep to what foreign code expects of it |
| [`binding_row`](#binding_row) | whether a binding is one of mink's rows |
| [`visibility_row`](#visibility_row) | whether a visibility is one of mink's rows |
| [`same`](#same) | whether two linkages state the same rows and the same marks |
| [`external`](#external) | other objects may refer to the symbol, so another module may define it |
| [`overridable`](#overridable) | a definition elsewhere may override the symbol's at link time, as only a replaceable mark can make use of |
| [`local`](#local) | the linkage of a copy made local to its module for a constant-time caller: local and nothing else, never merged nor replaceable whatever the shared definition it stands in for is, so no definition elsewhere in the link stands for it |
| [`exportable`](#exportable) | other images may see the symbol, so a shared image may export it |

---

## Types

### Linkage

```mach
pub rec Linkage {
    binding:     *mink.model.symbol.Binding;
    visibility:  *mink.model.symbol.Visibility;
    export:      bool;
    replaceable: bool;
    merged:      opt[u64];
    shared:      bool;
    naming:      Naming;
}
```

how far a function or global is seen

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `*mink.model.symbol.Binding` | how far other objects see it, a row of mink's symbol bindings |
| `visibility` | `*mink.model.symbol.Visibility` | how far other images see it, a row of mink's symbol visibilities |
| `export` | `bool` | a shared image built from it exports it by its symbol name |
| `replaceable` | `bool` | a definition elsewhere with a body or value of its own may stand for this one at link time, so nothing may be assumed of this one. a weak symbol without it is an instance, every definition of its name equivalent |
| `merged` | `opt[u64]` | the identity of a merged definition (mink.model.merged), every object needing it holding a copy and the link keeping one: what the definition was made from, so every copy of its name and identity is the same function. none for any other symbol |
| `shared` | `bool` | a merged definition the objects built with this one refer to and hold no copy of, so this object keeps it whether or not it names it, and may offer it (`mirl.opt.offer`) as it does any function others name. false for a copy, which only its own object reads |
| `naming` | `Naming` | which code may name the symbol (`Naming`), foreign where the front end states nothing |

### Naming

```mach
pub tag Naming: u8 {
    foreign;
    program;
    unit;
}
```

which code may name a symbol, widest first. it speaks of naming alone: a reference by the symbol, as a call, an
address constant, an initial value or an inline block's text. where a value holding an address travels afterwards
is the reading code's to judge, since the unit that takes the address sees it

| Case | Payload | |
| :--- | :--- | :--- |
| `foreign` |  | code the front end did not make may name it, as C may name an `ext`, exported or explicitly named symbol, a loader may run it or another definition replace it. a symbol no front end states the naming of |
| `program` |  | only units the front end made, compiled under its contract, name it, as one module names another's function by its own mangled name |
| `unit` |  | only its own unit names it, and the pieces of the unit's offer (`mirl.opt.offer`), which widens to program every symbol of the unit's a written piece names. a symbol bound `local` is unit whatever it states |

## Functions

### same_naming

```mach
pub fun same_naming(a: Naming, b: Naming) bool
```

whether two namings are one

### naming

```mach
pub fun naming(l: Linkage) Naming
```

which code may name a symbol of linkage `l`: its stated naming, but unit for a symbol bound `local`, which no other
object can name whatever it states

### unit

```mach
pub fun unit(l: Linkage) bool
```

whether only the symbol's own unit and the pieces of its offer name it

### object_kept

```mach
pub fun object_kept(l: Linkage) bool
```

whether a definition of linkage `l` serves only the references of its own object, so the object may drop it once
none of them names it: a unit symbol, or a copy of a merged definition no image exports

### copied

```mach
pub fun copied(l: Linkage) bool
```

whether a definition of linkage `l` is a copy every object naming it holds one of: a merged definition
(mink.model.merged) that no other object refers to this one's for

### foreign

```mach
pub fun foreign(l: Linkage) bool
```

whether code the front end did not make may name the symbol, so every reference of its must keep to what foreign
code expects of it

### binding_row

```mach
pub fun binding_row(b: *mink.model.symbol.Binding) bool
```

whether a binding is one of mink's rows

### visibility_row

```mach
pub fun visibility_row(v: *mink.model.symbol.Visibility) bool
```

whether a visibility is one of mink's rows

### same

```mach
pub fun same(a: Linkage, b: Linkage) bool
```

whether two linkages state the same rows and the same marks

### external

```mach
pub fun external(l: Linkage) bool
```

other objects may refer to the symbol, so another module may define it

### overridable

```mach
pub fun overridable(l: Linkage) bool
```

a definition elsewhere may override the symbol's at link time, as only a
replaceable mark can make use of

### local

```mach
pub fun local() Linkage
```

the linkage of a copy made local to its module for a constant-time caller: local and nothing else, never merged nor
replaceable whatever the shared definition it stands in for is, so no definition elsewhere in the link stands for it

### exportable

```mach
pub fun exportable(l: Linkage) bool
```

other images may see the symbol, so a shared image may export it

