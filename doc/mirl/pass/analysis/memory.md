[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **memory**

# mirl.pass.analysis.memory

resolve memory accesses, alias relationships and scoped proofs (doc/analysis/memory.md)

Source: [`src/pass/analysis/memory.mach`](../../../../src/pass/analysis/memory.mach)

Uses types from [`mirl.pass.refusal`](../refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Base`](#base) | `tag` | what an address is built from, which its offset is counted from |
| [`Origin`](#origin) | `rec` | a fresh object an address is built from |
| [`Offset`](#offset) | `rec` | an offset in bytes: scale times a value, plus a constant |
| [`Place`](#place) | `rec` | where an access lands at the block of the query |
| [`Alias`](#alias) | `tag` | whether two accesses may touch the same bytes |
| [`Effect`](#effect) | `rec` | what an instruction does to memory |
| [`Memory`](#memory) | `rec` | the memory analysis of one function |
| [`Span`](#span) | `rec` | the bounds a number takes, both inclusive |
| [`Class`](#class) | `rec` | the base of a place, for a table that keeps the accesses of each base together |
| [`Owned`](#owned) | `rec` | what the call holds of the bytes of a place from entry to return, ahead of any test the code makes |
| [`Moving`](#moving) | `rec` | how two accesses of one base lie whose offsets move apart: where one lies past the other in the bytes both step over, and over how many steps |
| [`Region`](#region) | `rec` | facts that hold across every execution of a memory access |
| [`Motion`](#motion) | `rec` | an access to be made where it need not have run |
| [`Barriers`](#barriers) | `rec` | the instructions of a set of blocks that write or order an access, by the group of each place they touch, which a load is asked against |

| Functions | |
| :--- | :--- |
| [`make`](#make) | the memory analysis of a function |
| [`same_base`](#same_base) | whether two bases are the one allocation, or the one pointer the walks back stopped at |
| [`group`](#group) | the group a place belongs to, for indexing accesses, told by its allocation |
| [`class_of`](#class_of) | the class of a place's base |
| [`class_private`](#class_private) | whether a base of this kind is a private slot or a pointer into one, which an access through no address never reaches |
| [`classes_alias`](#classes_alias) | whether `alias` may answer other than no for places of two different bases of these kinds |
| [`owned`](#owned-1) | what the call holds of the bytes of place `p` (`Owned`), the one question a pass asks before it tests a place apart from the other accesses of a loop or writes it where the loop may not have |
| [`alias`](#alias-1) | whether two accesses may touch the same bytes: by their offsets where those are counted from one base, and else by the allocations alone |
| [`lies_in`](#lies_in) | where access `b` lies in access `a`: the offset of its first byte past `a`'s where every byte `b` touches is one `a` touches, none where that is not known |
| [`distance`](#distance) | how many bytes past the first byte of access `a` the first byte of access `b` lies, as a signed number of the pointer's width, both of one base and one offset form, none where that is not known |
| [`moving`](#moving-1) | how access `b` lies past access `a` whatever the values their offsets read, both of one base, as two loops walk one array of records |
| [`at_offset`](#at_offset) | whether a place's bytes are the offsets themselves, at a constant offset: two such places of one base and no common byte never alias (`alias`), so a table of accesses may be indexed by offset |
| [`reached`](#reached) | the bytes access `b` may reach, as offsets from the base it shares with access `a`: the least, and one past the greatest, none where the two are of different bases, no range bounds where `b` starts, or its bytes may wrap |
| [`object_size`](#object_size) | the bytes of the object a base is (`object`), so no access from it reaches past them, none for a base of no object or of a type with no size |
| [`global_align`](#global_align) | the alignment the address of a global is known to have: its stated alignment, else its type's, or 1 where a definition elsewhere may replace it or its type has none here |
| [`place_align`](#place_align) | the alignment a place's address is known to have from its base and offset form, 1 where nothing is known: a slot's stated alignment, or a global's that no definition elsewhere may replace, its stated one or its type's, lowered by the greatest power of two each term of the offset is a multiple of |
| [`aligned`](#aligned) | the alignment address value `address` is known to have (`place_align`) |
| [`region`](#region-1) | discard offsets and bounds that may only hold within a single iteration |
| [`stream_region`](#stream_region) | resolve a stream once at its original access, before transforming the loop |
| [`independent`](#independent) | whether a store and another access cannot interfere, even on different trips |
| [`contained`](#contained) | whether the addresses an instruction forms through and all the bytes it reaches are readable wherever it runs |
| [`contained_at`](#contained_at) | the alignment proved by the addresses of an instruction's accesses if all their bytes are readable at block `at` |
| [`contains`](#contains) | whether a place lies at a constant offset inside a readable global or promised range |
| [`framed`](#framed) | whether every byte of a place, at a constant offset from its base, lies inside a slot of the function, whose storage the frame holds from entry to return |
| [`live_from`](#live_from) | whether a place lies inside a private slot (`framed`, `Place.private`) whose storage is the slot's own at every point block `at` reaches: no marker ends it, and none begins it or one that begins it dominates `at` |
| [`writable`](#writable) | whether every byte of place `p`, as bounded at block `at` by `Place.starts`, is proved writable there: inside a mutable parameter's promised bytes (`owned`), inside a live private frame slot (`live_from`), or inside a non-constant, non-literal, non-thread-local global with no stated section and no overridable declaration |
| [`spans`](#spans) | whether a global or parameter promise covers the address, every intermediate pointer and the bytes from `from` up to, not including, `to` past it, so a pass may access them where no access of the program reached them |
| [`fixed_span`](#fixed_span) | whether a fixed global covers the entire address chain and a nonempty run of bytes past it |
| [`moved`](#moved) | resolve an access anew where it will run, following the steps its copy will take |
| [`covered`](#covered) | whether every byte an access reaches was reached by another access, at an address that access's alignment already holds of it, so that once the other ran without a fault this one cannot fault either: each place of `i` lies, with a stated size, inside a place of `by` with a stated size, from the same base, the same multiple of the same value and both within one span of offsets, and the alignment `i` states divides the one `by` states and the distance between their starts |
| [`covers`](#covers) | whether an earlier access proves both the new chain and the requested bytes and alignment |
| [`effect_of`](#effect_of) | what an instruction does to memory in its own block |
| [`effect_at`](#effect_at) | what an instruction does to memory with the ranges and proofs at another block |
| [`fixed_read`](#fixed_read) | whether an effect only reads, unordered, through places every byte of which nothing writes during the call |
| [`dnit`](#dnit) | give back the storage of an effect |
| [`conflicts`](#conflicts) | whether two instructions' effects must keep their order |
| [`barriers_init`](#barriers_init) | no barriers, taking storage from `a` |
| [`barriers_clear`](#barriers_clear) | forget every barrier, keeping the storage |
| [`barriers_dnit`](#barriers_dnit) | give back the storage of barriers |
| [`barrier`](#barrier) | note instruction `i` of `mem`'s function into `x` where it writes memory or orders an access |
| [`barriers`](#barriers-1) | note every instruction of the blocks of `mem`'s function that writes memory or orders an access into `x` |
| [`invariant_load`](#invariant_load) | whether load `i` reads what no barrier of `x` may write: a load of one place, neither ordered nor reaching anywhere, that no barrier conflicts with, a load of a place no group holds asked of every barrier, since it may meet any |
| [`plain_store`](#plain_store) | whether barrier `at`, of effect `e`, is a plain store: one write through its address alone, neither ordered nor kept |
| [`exactly`](#exactly) | whether a write writes exactly the bytes a load reads at one of its places |
| [`blocker`](#blocker) | the store that keeps load `i` in the blocks the barriers `x` were noted from: the first of them, in the order they were noted, that may write what it reads, when every one that may touch it is a plain store that may write some of its bytes and none writes exactly them |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PRIVATE_SLOT` | `u32` | `0` | the base is a stack slot whose address stays private, which only the slot's own places reach |
| `SHARED_SLOT` | `u32` | `1` | the base is a stack slot an unknown address may reach |
| `SYMBOL_BASE` | `u32` | `2` | the base is a function or global |
| `VALUE_BASE` | `u32` | `3` | the base is a root value of no allocation known |
| `FRESH_BASE` | `u32` | `4` | the base is a call's fresh object |
| `UNKNOWN_BASE` | `u32` | `5` | the base is a pointer the walk back stopped at, not known to be formed from a private slot |
| `INSIDE_PRIVATE` | `u32` | `6` | the base is such a pointer formed from a private slot, which only the slot's own places reach |
| `GIVEN_BASE` | `u32` | `7` | the base is a root value the function was given (`Place.given`), which points into none of its slots |
| `CLASSES` | `u32` | `8` | how many kinds of base there are |

## Types

### Base

```mach
pub tag Base: u8 {
    unknown: Value;
    slot:    Instruction;
    symbol:  Symbol;
    value:   Value;
    fresh:   Origin;
}
```

what an address is built from, which its offset is counted from

| Case | Payload | |
| :--- | :--- | :--- |
| `unknown` | `Value` | only the pointer the walk back stopped at, whose own step no offset holds beside those past it. the allocation that pointer is formed from is the place's own to say (`Place.allocation`), and where in it is not known |
| `slot` | `Instruction` | the stack slot an `alloca` made |
| `symbol` | `Symbol` | a function or global |
| `value` | `Value` | the root value the address is built from, of no allocation known |
| `fresh` | `Origin` | the object a call's promised fresh pointer addresses, the root value being that pointer (`mirl.pass.analysis.fresh`) |

### Origin

```mach
pub rec Origin {
    value: Value;
    bit:   u32;
    root:  Value;
    held:  bool;
}
```

a fresh object an address is built from

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the call result the promise is of, which may hold the pointers to several objects |
| `bit` | `u32` | its bit in the masks of what values are apart from (`Place.apart`), which tells the objects of one result apart |
| `root` | `Value` | the pointer to the object the address is formed from, one of the values that are it exactly |
| `held` | `bool` | the promise is of a callee expanded in place, so another fresh pointer the callee made may address the object (`mirl.pass.analysis.fresh.held`) |

### Offset

```mach
pub rec Offset {
    has:      bool;
    value:    Value;
    scale:    i64;
    constant: i64;
    bits:     u32;
    unsigned: bool;
    exact:    bool;
}
```

an offset in bytes: scale times a value, plus a constant

| Field | Type | |
| :--- | :--- | :--- |
| `has` | `bool` | a value takes part |
| `value` | `Value` | that value |
| `scale` | `i64` | what the value is multiplied by |
| `constant` | `i64` | the constant added |
| `bits` | `u32` | the width of the address space's pointer, which the sum is taken to stay within as a signed number |
| `unsigned` | `bool` | the value is read as an unsigned number of its own width, which a value narrower than the pointer is when a zero extension widened it |
| `exact` | `bool` | two offsets of this form differ by a multiple of the scale as numbers and not only at the pointer's width. an address step multiplies as numbers do, since no program may rely on an address outside its space, while a product the program forms itself at the pointer's width may wrap, and a `ptr.add` cuts a value wider than the pointer off |

### Place

```mach
pub rec Place {
    address:    Value;
    base:       Base;
    offset:     Offset;
    allocation: Base;
    starts:     opt[Span];
    sized:      bool;
    size:       u64;
    private:    bool;
    given:      bool;
    space:      u32;
    memory:     opt[u32];
    apart:      u64;
    proved:     u64;
    fixed:      bool;
}
```

where an access lands at the block of the query. even a constant offset may depend on a range there: two terms
can cancel only after proving a narrow operation does not wrap. ask again at the destination before moving it

| Field | Type | |
| :--- | :--- | :--- |
| `address` | `Value` | the actual pointer, retained for speculation even where its steps cancel |
| `base` | `Base` | what the offset is counted from |
| `offset` | `Offset` | the byte offset from it |
| `allocation` | `Base` | what every step of the address starts from, a slot, a symbol, a fresh object or a root value, and unknown where the address starts from none of them. it is the base where the base is one of them. where the base is unknown it says only which object the address is formed from: nothing of the offset from it, nor that the access lies inside it |
| `starts` | `opt[Span]` | the least and greatest offset the access may start at, where the value ranges bound the offset's value at the access, or none |
| `sized` | `bool` | the access states how many bytes it covers |
| `size` | `u64` | that many bytes |
| `private` | `bool` | the allocation is a slot whose address never escapes, or escapes only to calls that keep it within the call (`kept_by_calls`), which an access through no address never reaches but such a call, which names it |
| `given` | `bool` | the allocation is a root value the function was given, a parameter of its entry. the caller formed it before any slot of the function was made, so it points into none of them, an escaped one among them |
| `space` | `u32` | the address space of the address, the default where it is no pointer |
| `memory` | `opt[u32]` | the memory the address's space reaches, as the target states it, none where the address is no pointer the target holds a space of |
| `apart` | `u64` | for an allocation of a root value or a fresh object, the fresh objects the pointer it is never points into, by their bits |
| `proved` | `u64` | the sides of the body's proofs the access stands on whose entry dominates its block, the bits of `Metadata.proved` |
| `fixed` | `bool` | it lies within the bytes the declaration promises ref of a parameter (`mirl.ir.function.Fact.ref`), or within a fixed global (`mirl.ir.module.fixed`), so no byte of it is written during the call by anyone |

### Alias

```mach
pub tag Alias: u8 {
    no;
    may;
    must;
}
```

whether two accesses may touch the same bytes

| Case | Payload | |
| :--- | :--- | :--- |
| `no` |  | they never do |
| `may` |  | they may |
| `must` |  | they touch exactly the same bytes |

### Effect

```mach
pub rec Effect {
    reads:    bool;
    writes:   bool;
    anywhere: bool;
    ordered:  bool;
    kept:     bool;
    places:   std.collections.vector.Vector[Place];
}
```

what an instruction does to memory

| Field | Type | |
| :--- | :--- | :--- |
| `reads` | `bool` | it may read |
| `writes` | `bool` | it may write |
| `anywhere` | `bool` | it may touch any byte but those of a private slot (`Place.private`), since it goes through no address. a call that reaches anywhere and is lent a private slot lists the slot among its places too |
| `ordered` | `bool` | it is ordered against every other access |
| `kept` | `bool` | its write is a fixed fact, read from the instruction's kept flag |
| `places` | `std.collections.vector.Vector[Place]` | where it reads or writes, one for each address operand it has, with no limit on how many. the caller gives them back with `dnit` |

### Memory

```mach
pub rec Memory {
    m:         *Module;
    f:         Function;
    r:         *Ranges;
    layout:    Layout;
    addresses: *Addresses;
    fresh:     opt[*Fresh];
    facts:     *std.collections.vector.Vector[Footprint];
    d:         *Dominance;
}
```

the memory analysis of one function. it holds nothing it read from the body,
and the cache keeps it across any edit on that ground (doc/analysis/journal.md):
a field that keeps a fact of the body between queries must give the registry
row an update that brings it up to date

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `f` | `Function` | the function |
| `r` | `*Ranges` | its value ranges, which prove an operation narrower than the pointer does not wrap, valid as long as the cache holds this |
| `layout` | `Layout` | the module's types laid out for the target |
| `addresses` | `*Addresses` | its slots' addresses, which say which slots escape, valid as long as the cache holds this |
| `fresh` | `opt[*Fresh]` | its fresh objects and what each value is apart from, valid as long as the cache holds this, none where no fresh object is known |
| `facts` | `*std.collections.vector.Vector[Footprint]` | pipeline summaries for direct calls |
| `d` | `*Dominance` | its dominance, which says where a proof holds, valid as long as the cache holds this |

### Span

```mach
pub rec Span {
    lo: i128;
    hi: i128;
}
```

the bounds a number takes, both inclusive

| Field | Type | |
| :--- | :--- | :--- |
| `lo` | `i128` | the least |
| `hi` | `i128` | the greatest |

### Class

```mach
pub rec Class {
    key:  u64;
    kind: u32;
}
```

the base of a place, for a table that keeps the accesses of each base together

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u64` | tells the base from every other one (`same_base`) |
| `kind` | `u32` | what the base is |

### Owned

```mach
pub rec Owned {
    apart:    bool;
    writable: bool;
}
```

what the call holds of the bytes of a place from entry to return, ahead of any test the code makes

| Field | Type | |
| :--- | :--- | :--- |
| `apart` | `bool` | no access through another base touches them, so no test need hold them apart |
| `writable` | `bool` | they may be written at any point of the call, so a write of what they hold changes nothing a reader sees |

### Moving

```mach
pub rec Moving {
    past:   u64;
    stride: u64;
    places: opt[u64];
}
```

how two accesses of one base lie whose offsets move apart: where one lies past the other in the bytes both step over,
and over how many steps

| Field | Type | |
| :--- | :--- | :--- |
| `past` | `u64` | how many bytes past the first access's first byte the second's lies, modulo the stride |
| `stride` | `u64` | the bytes every step of either moves it by a multiple of |
| `places` | `opt[u64]` | the steps from the least offset either starts at to the greatest, none where no range bounds them |

### Region

```mach
pub rec Region {
    allocation: Base;
    private:    bool;
    given:      bool;
    memory:     opt[u32];
    proved:     u64;
}
```

facts that hold across every execution of a memory access

| Field | Type | |
| :--- | :--- | :--- |
| `allocation` | `Base` | what the access is formed from (`Place.allocation`) |
| `private` | `bool` | the allocation is a private slot (`Place.private`) |
| `given` | `bool` | the allocation is a root value the function was given (`Place.given`) |
| `memory` | `opt[u32]` | target memory containing the access |
| `proved` | `u64` | proof sides in scope at the access |

### Motion

```mach
pub rec Motion {
    address: Value;
    size:    u64;
    at:      Block;
    edge:    *Edge;
}
```

an access to be made where it need not have run

| Field | Type | |
| :--- | :--- | :--- |
| `address` | `Value` | the pointer actually used, not another access's alias |
| `size` | `u64` | the number of bytes |
| `at` | `Block` | the block whose ranges hold |
| `edge` | `*Edge` | for a copy over an incoming edge from that block, the edge giving all its arguments, else nil |

### Barriers

```mach
pub rec Barriers {
    effects: std.collections.vector.Vector[Effect];
    at:      std.collections.vector.Vector[Instruction];
    links:   std.collections.vector.Vector[Link];
    heads:   std.collections.map.Map[u64, u32];
    wild:    u32;
}
```

the instructions of a set of blocks that write or order an access, by the group of each place they touch, which a
load is asked against

| Field | Type | |
| :--- | :--- | :--- |
| `effects` | `std.collections.vector.Vector[Effect]` | the effect of each, in the order the blocks and their instructions were walked |
| `at` | `std.collections.vector.Vector[Instruction]` | the instruction of each effect, by its position |
| `links` | `std.collections.vector.Vector[Link]` | links of the chains of them |
| `heads` | `std.collections.map.Map[u64, u32]` | for each group of places, the first link of those that touch it |
| `wild` | `u32` | the first link of those that may touch any group |

## Functions

### make

```mach
pub fun make(m: *Module, t: *Target, ctx: opt[*masc.core.state.Context], f: Function, r: *Ranges, ad: *Addresses, fr: opt[*Fresh], d: *Dominance, facts: *std.collections.vector.Vector[Footprint]) Memory
```

the memory analysis of a function

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `t` | the target |
| `ctx` | the context the build's selection opened, none when it has none, which the layout of vectors reads |
| `f` | the function |
| `r` | its ranges |
| `ad` | the addresses of its slots |
| `fr` | its fresh pointers, none where they are not known |
| `d` | its dominance |
| `facts` | each function's footprint of its parameters, as `arguments.lookup` reads it |

### same_base

```mach
pub fun same_base(a: Base, b: Base) bool
```

whether two bases are the one allocation, or the one pointer the walks back stopped at

### group

```mach
pub fun group(p: Place) opt[u64]
```

the group a place belongs to, for indexing accesses, told by its allocation

two places of different groups never alias, so a table of accesses by group
is asked about the group of a place alone. a place with no group may alias
any place of any group, and so must be asked of every access, or of the kinds of
base they have (`classes_alias`), which no group's number is among.

### class_of

```mach
pub fun class_of(p: Place) Class
```

the class of a place's base

### class_private

```mach
pub fun class_private(kind: u32) bool
```

whether a base of this kind is a private slot or a pointer into one, which an access through no address never reaches

### classes_alias

```mach
pub fun classes_alias(a: u32, b: u32) bool
```

whether `alias` may answer other than no for places of two different bases of these kinds

### owned

```mach
pub fun owned(mem: *Memory, p: Place) Owned
```

what the call holds of the bytes of place `p` (`Owned`), the one question a pass asks before it tests a place apart
from the other accesses of a loop or writes it where the loop may not have. a place at a constant offset inside the
bytes a mut or ref parameter's promise lets the whole call reach is held apart, as the promise states apart of the
parameter, and inside a mut's it is held writable too, so a pass may make a store the program's path skipped, as
the final store of a field kept in a register, where the value stored is what the bytes hold on that path

### alias

```mach
pub fun alias(a: Place, b: Place) Alias
```

whether two accesses may touch the same bytes: by their offsets where those are counted from one base, and else by the
allocations alone

### lies_in

```mach
pub fun lies_in(a: Place, b: Place) opt[u64]
```

where access `b` lies in access `a`: the offset of its first byte past `a`'s
where every byte `b` touches is one `a` touches, none where that is not known

### distance

```mach
pub fun distance(a: Place, b: Place) opt[i64]
```

how many bytes past the first byte of access `a` the first byte of access `b` lies, as a signed number of the
pointer's width, both of one base and one offset form, none where that is not known. addresses wrap at that width, so
two offsets near its two ends lie as few bytes apart as the number says

### moving

```mach
pub fun moving(a: Place, b: Place) opt[Moving]
```

how access `b` lies past access `a` whatever the values their offsets read, both of one base, as two loops walk one
array of records. offsets no range bounds may wrap at the pointer's width, which keeps only what a power of two
divides, so the stride is then the power of two in the one the two share. it states where the two may meet and not
that they do

| Parameter | |
| :--- | :--- |
| `a` | one access |
| `b` | the other |
| **returns** | how they lie, none where that is not known or neither moves |

### at_offset

```mach
pub fun at_offset(p: Place) bool
```

whether a place's bytes are the offsets themselves, at a constant offset: two
such places of one base and no common byte never alias (`alias`), so a table
of accesses may be indexed by offset

### reached

```mach
pub fun reached(a: Place, b: Place) opt[Span]
```

the bytes access `b` may reach, as offsets from the base it shares with access `a`: the least, and one past the
greatest, none where the two are of different bases, no range bounds where `b` starts, or its bytes may wrap

### object_size

```mach
pub fun object_size(mem: *Memory, b: Base) opt[u64]
```

the bytes of the object a base is (`object`), so no access from it reaches past them, none for a base of no object
or of a type with no size

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `b` | the base |
| **returns** | its size |

### global_align

```mach
pub fun global_align(m: *Module, l: *Layout, g: Global) u64
```

the alignment the address of a global is known to have: its stated alignment, else its type's, or 1 where a
definition elsewhere may replace it or its type has none here

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `l` | the layout |
| `g` | the global |
| **returns** | the alignment, a power of two |

### place_align

```mach
pub fun place_align(mem: *Memory, b: *Body, p: *Place) u64
```

the alignment a place's address is known to have from its base and offset form, 1 where nothing is known: a slot's
stated alignment, or a global's that no definition elsewhere may replace, its stated one or its type's, lowered by
the greatest power of two each term of the offset is a multiple of

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `b` | the body the place is of |
| `p` | the place |
| **returns** | the alignment, a power of two |

### aligned

```mach
pub fun aligned(mem: *Memory, address: Value) res[u64, mirl.pass.refusal.Error]
```

the alignment address value `address` is known to have (`place_align`)

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `address` | the address |
| **returns** | the alignment, a power of two, or why the query was refused |

### region

```mach
pub fun region(p: *Place) Region
```

discard offsets and bounds that may only hold within a single iteration

| Parameter | |
| :--- | :--- |
| `p` | a place from effect_of |
| **returns** | the facts shared by all iterations |

### stream_region

```mach
pub fun stream_region(mem: *Memory, access: *InstructionData, base: Value) res[Region, mirl.pass.refusal.Error]
```

resolve a stream once at its original access, before transforming the loop

| Parameter | |
| :--- | :--- |
| `mem` | memory analysis for the function |
| `access` | the original load or store |
| `base` | the pointer indexed by this access |
| **returns** | the stream's region or a failure reading the function |

### independent

```mach
pub fun independent(mem: *Memory, store: Region, other: Region) bool
```

whether a store and another access cannot interfere, even on different trips

| Parameter | |
| :--- | :--- |
| `mem` | memory analysis for the function |
| `store` | region written by the store |
| `other` | region read or written by the other access |
| **returns** | true for distinct storage or an access proof covering every pair of trips |

### contained

```mach
pub fun contained(mem: *Memory, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether the addresses an instruction forms through and all the bytes it reaches are readable wherever it runs.
every step must be known without any block's ranges. like `contains` this does not prove the instruction's stated alignment

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `i` | the instruction |
| **returns** | whether the bytes are readable, or why the query was refused |

### contained_at

```mach
pub fun contained_at(mem: *Memory, i: Instruction, at: Block) res[opt[u64], mirl.pass.refusal.Error]
```

the alignment proved by the addresses of an instruction's accesses if all their bytes are readable at block `at`.
the bytes and every pointer they are reached through must be in range there

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `i` | the instruction, with the same operands |
| `at` | the block where it would run |
| **returns** | the common alignment, none unless contained, or why the query was refused |

### contains

```mach
pub fun contains(mem: *Memory, p: Place) bool
```

whether a place lies at a constant offset inside a readable global or promised range. like `framed`, `owned` and
`place_align`, this answers only about the final bytes where the offset was proved, not the chain (`moved`)

### framed

```mach
pub fun framed(mem: *Memory, p: Place) bool
```

whether every byte of a place, at a constant offset from its base, lies inside a slot of the function, whose storage
the frame holds from entry to return. this says nothing of the intermediate pointers (`moved`)

### live_from

```mach
pub fun live_from(mem: *Memory, p: Place, at: Block) res[bool, mirl.pass.refusal.Error]
```

whether a place lies inside a private slot (`framed`, `Place.private`) whose storage is the slot's own at every
point block `at` reaches: no marker ends it, and none begins it or one that begins it dominates `at`. a write of the
place there changes no byte another access reads but the slot's own

### writable

```mach
pub fun writable(mem: *Memory, p: Place, at: Block) res[bool, mirl.pass.refusal.Error]
```

whether every byte of place `p`, as bounded at block `at` by `Place.starts`, is proved writable there: inside a
mutable parameter's promised bytes (`owned`), inside a live private frame slot (`live_from`), or inside a non-constant,
non-literal, non-thread-local global with no stated section and no overridable declaration

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `p` | the place |
| `at` | the block where it is written |
| **returns** | whether every byte is proved writable, or why the query was refused |

### spans

```mach
pub fun spans(mem: *Memory, address: Value, from: i64, to: i64) res[bool, mirl.pass.refusal.Error]
```

whether a global or parameter promise covers the address, every intermediate pointer and the bytes from `from`
up to, not including, `to` past it, so a pass may access them where no access of the program reached them

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `address` | the address |
| `from` | the first byte past it |
| `to` | the byte past the last |
| **returns** | whether the range and address chain are covered, or why the query was refused |

### fixed_span

```mach
pub fun fixed_span(mem: *Memory, root: Base, address: Value, from: i64, to: i64) res[bool, mirl.pass.refusal.Error]
```

whether a fixed global covers the entire address chain and a nonempty run of bytes past it. check the root
again without the ranges at the original access, and count the base's own offset through the last byte

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `root` | the original access's root |
| `address` | the address the run is indexed from |
| `from` | the first byte past it |
| `to` | the byte past the last |
| **returns** | whether all the bytes are immutable, or why the query was refused |

### moved

```mach
pub fun moved(mem: *Memory, m: Motion, frame: bool) res[opt[u64], mirl.pass.refusal.Error]
```

resolve an access anew where it will run, following the steps its copy will take

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `m` | the access and its destination |
| `frame` | whether the caller accounts for slot markers, so a slot may prove the access too |
| **returns** | its alignment if the entire chain and access are contained, none otherwise, or why the query was refused |

### covered

```mach
pub fun covered(mem: *Memory, i: Instruction, by: Instruction, at: Block) res[bool, mirl.pass.refusal.Error]
```

whether every byte an access reaches was reached by another access, at an
address that access's alignment already holds of it, so that once the other
ran without a fault this one cannot fault either: each place of `i` lies,
with a stated size, inside a place of `by` with a stated size, from the same
base, the same multiple of the same value and both within one span of
offsets, and the alignment `i` states divides the one `by` states and the
distance between their starts. the chain must also be the same or proved
in range (`through`). the caller accounts for intervening instructions

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `i` | the access asked of |
| `by` | the access that ran before it |
| `at` | the block where both accesses will run |
| **returns** | whether the earlier access covers it there, or why the query was refused |

### covers

```mach
pub fun covers(mem: *Memory, d: *InstructionData, e: *Effect, m: Motion, align: u64) res[bool, mirl.pass.refusal.Error]
```

whether an earlier access proves both the new chain and the requested bytes and alignment. a masked
access may have skipped every lane

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `d` | the earlier access |
| `e` | its effect where it runs |
| `m` | the access to cover at that same site |
| `align` | the required alignment |
| **returns** | whether the earlier access covers it, or why the query was refused |

### effect_of

```mach
pub fun effect_of(mem: *Memory, i: Instruction) res[Effect, mirl.pass.refusal.Error]
```

what an instruction does to memory in its own block

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `i` | the instruction |
| **returns** | its effect, or why the query was refused |

### effect_at

```mach
pub fun effect_at(mem: *Memory, i: Instruction, at: Block) res[Effect, mirl.pass.refusal.Error]
```

what an instruction does to memory with the ranges and proofs at another block

| Parameter | |
| :--- | :--- |
| `mem` | the analysis |
| `i` | the instruction, with the same operands |
| `at` | the block where the effect is needed |
| **returns** | its effect there, or why the query was refused |

### fixed_read

```mach
pub fun fixed_read(e: Effect) bool
```

whether an effect only reads, unordered, through places every byte of which nothing writes during the call

### dnit

```mach
pub fun dnit(e: *Effect) err[std.allocator.Error]
```

give back the storage of an effect

### conflicts

```mach
pub fun conflicts(a: Effect, b: Effect) bool
```

whether two instructions' effects must keep their order. an effect through
no address meets every byte the other may touch outside the slots whose
address never escapes, and every pair of their places is compared. a read of
bytes nothing writes during the call meets nothing

### barriers_init

```mach
pub fun barriers_init(a: *std.allocator.Allocator) Barriers
```

no barriers, taking storage from `a`

### barriers_clear

```mach
pub fun barriers_clear(x: *Barriers)
```

forget every barrier, keeping the storage

### barriers_dnit

```mach
pub fun barriers_dnit(x: *Barriers)
```

give back the storage of barriers

### barrier

```mach
pub fun barrier(mem: *Memory, i: Instruction, x: *Barriers) err[mirl.pass.refusal.Error]
```

note instruction `i` of `mem`'s function into `x` where it writes memory or orders an access

### barriers

```mach
pub fun barriers(mem: *Memory, blocks: Slice[u32], x: *Barriers) err[mirl.pass.refusal.Error]
```

note every instruction of the blocks of `mem`'s function that writes memory or orders an access into `x`

### invariant_load

```mach
pub fun invariant_load(mem: *Memory, x: *Barriers, i: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether load `i` reads what no barrier of `x` may write: a load of one place, neither ordered nor reaching anywhere,
that no barrier conflicts with, a load of a place no group holds asked of every barrier, since it may meet any. a load
that reads from blocks whose writes and orders `x` notes, at an address that does not change while they run, reads
the same bytes each time they run

### plain_store

```mach
pub fun plain_store(mem: *Memory, at: Instruction, e: Effect) bool
```

whether barrier `at`, of effect `e`, is a plain store: one write through its address alone, neither ordered nor kept

### exactly

```mach
pub fun exactly(write: Effect, load: Effect) bool
```

whether a write writes exactly the bytes a load reads at one of its places

### blocker

```mach
pub fun blocker(mem: *Memory, x: *Barriers, i: Instruction) res[opt[Instruction], mirl.pass.refusal.Error]
```

the store that keeps load `i` in the blocks the barriers `x` were noted from: the first of them, in the order they
were noted, that may write what it reads, when every one that may touch it is a plain store that may write some of
its bytes and none writes exactly them. none where no barrier touches it, or where one that does is anything else,
a call, a fence or an ordered access, or a store of the very bytes it reads, which no promise of the source that the
two lie apart could free. it reads the barriers and changes nothing

