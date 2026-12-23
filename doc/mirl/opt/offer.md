[mirl](../README.md) / [opt](README.md) / **offer**

# mirl.opt.offer

serialise and select available inline bodies

Source: [`src/opt/offer.mach`](../../../src/opt/offer.mach)

Uses types from [`mirl.ir.text.parse.refusal`](../ir/text/parse/refusal.md), [`mirl.ir.text.printer`](../ir/text/printer.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why an offer was not made or not read |
| [`Piece`](#piece) | `rec` | a piece of an offer as its names list states it |
| [`Selection`](#selection) | `rec` | the pieces of one offer an importer binds, chosen on its module as lowered (`choose`), drawn from the allocator of the choice |
| [`Choice`](#choice) | `rec` | the pieces module m binds from the offers added to it (`choose`), chosen on m as lowered before any is bound: each piece whose function m declares, with the signature the piece states, and does not define, and each piece of any offer added whose function a chosen piece declares, whichever offer states the declaration |

| Functions | |
| :--- | :--- |
| [`wanted`](#wanted) | whether a build of setting `o` makes offers: it runs the inliner, their one reader |
| [`write`](#write) | write module m's offer to `w`, a piece per offered function, and its names list to `names` |
| [`choice_init`](#choice_init) | a choice for module m that holds no offer, at its place `c`, which must not move until `choice_dnit`, its storage from `a` |
| [`choice_dnit`](#choice_dnit) | a choice's storage given back |
| [`offers_added`](#offers_added) | how many offers the choice holds |
| [`chosen_count`](#chosen_count) | how many pieces of offer `i`, by the order offers were added in, the choice binds |
| [`active`](#active) | offers selected at least once in order of discovery |
| [`selection_of`](#selection_of) | the pieces of offer `i`, by the order offers were added in, as `bind` reads them, valid until the next `choose` |
| [`choose`](#choose) | add to the choice the offer whose names list is `names` and whose text is `size` bytes long, and choose its pieces the choice binds: each whose function the module declares or a piece already chosen declares, and through them every piece of any offer added their own declarations name |
| [`bind`](#bind) | bind into module m, in order, each piece `s` chose of the offer whose text is `text` and names list `names` that fits m as it stands, scratch storage from `a` |

---

## Types

### Error

```mach
pub tag Error: u8 {
    text:     mirl.ir.text.printer.Error;
    refused:  mirl.pass.refusal.Error;
    attached: mirl.ir.text.parse.refusal.Error;
    index;
    alloc: std.allocator.Error;
}
```

why an offer was not made or not read

| Case | Payload | |
| :--- | :--- | :--- |
| `text` | `mirl.ir.text.printer.Error` | its text was not written |
| `refused` | `mirl.pass.refusal.Error` | a body's size was not measured |
| `attached` | `mirl.ir.text.parse.refusal.Error` | an importer's module did not read it |
| `index` |  | its names list is not one `write` makes |
| `alloc` | `std.allocator.Error` | the allocator refused storage for choosing its pieces |

### Piece

```mach
pub rec Piece {
    start:     usize;
    length:    usize;
    signature: View;
    name:      View;
    from:      usize;
    to:        usize;
}
```

a piece of an offer as its names list states it

| Field | Type | |
| :--- | :--- | :--- |
| `start` | `usize` | where its text starts in the offer's text |
| `length` | `usize` | the length of its text |
| `signature` | `View` | its function's signature as the names list spells it, a view of the names list |
| `name` | `View` | its function's name, a view of the names list |
| `from` | `usize` | where the lines of the symbols it declares start in the names list |
| `to` | `usize` | where they end |

### Selection

```mach
pub rec Selection {
    names:  View;
    count:  usize;
    pieces: Slice[Piece];
    chosen: *bool;
}
```

the pieces of one offer an importer binds, chosen on its module as lowered (`choose`), drawn from the allocator of
the choice

| Field | Type | |
| :--- | :--- | :--- |
| `names` | `View` | borrowed symbol index for this offer |
| `count` | `usize` | number of selected pieces |
| `pieces` | `Slice[Piece]` | every piece of the offer |
| `chosen` | `*bool` | per piece, whether the importer binds it where it fits |

### Choice

```mach
pub rec Choice {
    m:        *Module;
    a:        *std.allocator.Allocator;
    offers:   std.collections.vector.Vector[Selection];
    active:   std.collections.vector.Vector[u32];
    entries:  std.collections.vector.Vector[Entry];
    index:    std.collections.index.Index;
    wanted:   std.collections.map.MapBy[View, bool];
    todo:     std.collections.vector.Vector[u32];
    spelling: Spelling;
}
```

the pieces module m binds from the offers added to it (`choose`), chosen on m as lowered before any is bound: each
piece whose function m declares, with the signature the piece states, and does not define, and each piece of any
offer added whose function a chosen piece declares, whichever offer states the declaration. the pieces chosen
depend on which offers are added and never on their order. the names lists added are read in place, so each must
outlive the choice

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `a` | `*std.allocator.Allocator` | where every part is drawn from |
| `offers` | `std.collections.vector.Vector[Selection]` | per offer added, its pieces and which are chosen |
| `active` | `std.collections.vector.Vector[u32]` | offers in order of first selection |
| `entries` | `std.collections.vector.Vector[Entry]` | every piece of every offer added |
| `index` | `std.collections.index.Index` | the hash of the function each entry gives a body for, by position in `entries` |
| `wanted` | `std.collections.map.MapBy[View, bool]` | every function a chosen piece declares |
| `todo` | `std.collections.vector.Vector[u32]` | the entries of chosen pieces whose declarations are not yet followed |
| `spelling` | `Spelling` | m's signatures spelled as a names list spells them |

## Functions

### wanted

```mach
pub fun wanted(o: *Optimise) bool
```

whether a build of setting `o` makes offers: it runs the inliner, their one reader

### write

```mach
pub fun write(w: *std.io.writer.Writer, names: *std.io.writer.Writer, m: *Module) err[Error]
```

write module m's offer to `w`, a piece per offered function, and its names list to `names`. a module that offers
nothing writes nothing to either. every unit function and global a written piece names is widened to program first
(`widened`), so each piece states the naming the module compiles under, and the module's inliner and its erasure of
unit functions keep what an importer of the offer may call

### choice_init

```mach
pub fun choice_init(c: *Choice, m: *Module, a: *std.allocator.Allocator)
```

a choice for module m that holds no offer, at its place `c`, which must not move until `choice_dnit`, its storage
from `a`

### choice_dnit

```mach
pub fun choice_dnit(c: *Choice)
```

a choice's storage given back

### offers_added

```mach
pub fun offers_added(c: *Choice) usize
```

how many offers the choice holds

### chosen_count

```mach
pub fun chosen_count(c: *Choice, i: usize) usize
```

how many pieces of offer `i`, by the order offers were added in, the choice binds

### active

```mach
pub fun active(c: *Choice) Slice[u32]
```

offers selected at least once in order of discovery

| Parameter | |
| :--- | :--- |
| `c` | choice whose storage backs the slice |
| **returns** | indices valid until the next choose |

### selection_of

```mach
pub fun selection_of(c: *Choice, i: usize) *Selection
```

the pieces of offer `i`, by the order offers were added in, as `bind` reads them, valid until the next `choose`

### choose

```mach
pub fun choose(c: *Choice, names: View, size: usize) err[Error]
```

add to the choice the offer whose names list is `names` and whose text is `size` bytes long, and choose its pieces
the choice binds: each whose function the module declares or a piece already chosen declares, and through them every
piece of any offer added their own declarations name. the offer is the next by the order offers were added in

### bind

```mach
pub fun bind(m: *Module, a: *std.allocator.Allocator, text: View, names: View, s: *Selection) err[Error]
```

bind into module m, in order, each piece `s` chose of the offer whose text is `text` and names list `names` that
fits m as it stands, scratch storage from `a`. a piece that does not fit is left out alone. a refusal is a defect
of the offer, and leaves what was read before it in the module

