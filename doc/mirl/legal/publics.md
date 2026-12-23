[mirl](../README.md) / [legal](README.md) / **publics**

# mirl.legal.publics

the public byte ranges of a value of `size` bytes held in memory, as a slot's statement
(`Metadata.publics`) states them: ascending, none empty, overlapping or touching another, none
where every byte is secret. a legalisation that holds a value in a slot of its own states the
value's ranges on the slot, so a copy of it moves its public bytes as public and a public member
stays public past it (mirl.legal.aggregate, mirl.legal.bulk)

Source: [`src/legal/publics.mach`](../../../src/legal/publics.mach)

Uses types from [`mirl.ir.module`](../ir/module.md).

| Functions | |
| :--- | :--- |
| [`whole`](#whole) | every byte of `size` public |
| [`of_secrecy`](#of_secrecy) | the bytes of `size` a declaration's statement `s` of a value's secrecy leaves public, as a callee's declaration states its parameters' and its result's from their source types: every byte no secret range covers |
| [`at`](#at) | the public ranges `size` bytes at `address` hold, as the statement of the slot the address lies in at a constant offset states them, from the address: none where it lies in no slot, at no constant offset, or in one that states nothing |
| [`covers`](#covers) | whether every byte of at..at+n is public in `ranges` |
| [`both`](#both) | the bytes public in both |
| [`over`](#over) | `base` with its bytes at..at+size those of `part`, a value of `size` bytes, written over them |
| [`declared`](#declared) | the statement a slot of `size` bytes states where a declaration `s` states the secrecy of the value it holds (`of_secrecy`), NO_PUBLICS for no declaration |
| [`stated`](#stated) | the statement a slot holding a value with public ranges `ranges` states, NO_PUBLICS for none known |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `Slice[Range]` | `Slice[Range]{...}` | no public byte |

## Functions

### whole

```mach
pub fun whole(a: *std.allocator.Allocator, size: u64) opt[Slice[Range]]
```

every byte of `size` public

### of_secrecy

```mach
pub fun of_secrecy(a: *std.allocator.Allocator, size: u64, s: Secrecy) opt[Slice[Range]]
```

the bytes of `size` a declaration's statement `s` of a value's secrecy leaves public, as a callee's declaration
states its parameters' and its result's from their source types: every byte no secret range covers

### at

```mach
pub fun at(a: *std.allocator.Allocator, mo: *Module, l: *Layout, b: *Body, address: Value, size: u64) opt[Slice[Range]]
```

the public ranges `size` bytes at `address` hold, as the statement of the slot the address lies in at a constant
offset states them, from the address: none where it lies in no slot, at no constant offset, or in one that states
nothing

### covers

```mach
pub fun covers(ranges: Slice[Range], at: u64, n: u64) bool
```

whether every byte of at..at+n is public in `ranges`

### both

```mach
pub fun both(a: *std.allocator.Allocator, x: Slice[Range], y: Slice[Range]) opt[Slice[Range]]
```

the bytes public in both

### over

```mach
pub fun over(a: *std.allocator.Allocator, base: Slice[Range], at: u64, size: u64, part: Slice[Range]) opt[Slice[Range]]
```

`base` with its bytes at..at+size those of `part`, a value of `size` bytes, written over them

### declared

```mach
pub fun declared(mo: *Module, size: u64, s: opt[Secrecy]) res[Publics, mirl.ir.module.Error]
```

the statement a slot of `size` bytes states where a declaration `s` states the secrecy of the value it holds
(`of_secrecy`), NO_PUBLICS for no declaration

### stated

```mach
pub fun stated(mo: *Module, ranges: opt[Slice[Range]]) res[Publics, mirl.ir.module.Error]
```

the statement a slot holding a value with public ranges `ranges` states, NO_PUBLICS for none known

