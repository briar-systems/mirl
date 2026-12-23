[mirl](../README.md) / [target](README.md) / **layout**

# mirl.target.layout

data layout: the size, alignment and member offsets of any ir type

the one routine every reader asks, the front end, the backend and each debug
producer alike, so no other module computes a size, an alignment, an offset
or a stride. it reads a type table, the target's widths and alignments, and
the rules of the address space a type is laid out in. the table need not be
a module's: a front end lays its own types out before it builds any module
by interning them in a table of its own and asking `of` over it, so a
packed or over-aligned record, a union and an opaque type of a size and an
alignment, a structure of bytes at a stated alignment, are laid out here.

each type is laid out once, in id order, onto the sheet its rules write in
the module's type table, and a question reads that row. a module names one
target, so a sheet needs no key but its rules. what turns on the build, a
vector the target aligns by its registers or a pointer under an addressing
model, is left open on the sheet and worked out per build, since one table
is read under a build's context and under none.

vulkan's block rules are the one other set of rules here, and no space lays
a type out by them: memory a host shares holds a record as the host lays it
out, so a target asks whether a layout keeps them (`breaks`) and what
alignment they hold a type to (`block_align`).

Source: [`src/target/layout.mach`](../../../src/target/layout.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Layout`](#layout) | `rec` | the types of one table laid out for one target and build |
| [`Alignment`](#alignment) | `tag` | the alignment vulkan holds a member of a block, or of the memory a buffer reference reaches, to (vulkan, "offset and stride assignment") |
| [`Block`](#block) | `rec` | the rules vulkan holds the memory of a block, or the memory a buffer reference reaches, to |
| [`Broken`](#broken) | `rec` | how a layout breaks a block's rules: the byte it places a member or an element at, and where the rules would |

| Functions | |
| :--- | :--- |
| [`of`](#of) | the layout of a module's types for a target under a build's context |
| [`extent`](#extent) | the size and alignment of a type |
| [`size`](#size) | the size in bytes of a type in an address space |
| [`align`](#align) | the alignment in bytes of a type in an address space |
| [`natural`](#natural) | the alignment a type's members give it, before any alignment an aggregate states for itself is applied (aapcs64, "composite types", the natural alignment): a structure's or a union's strictest member's, each at the alignment of its own type with what that states, and 1 where it is packed |
| [`offset`](#offset) | the byte offset of a member of a structure or union |
| [`apart`](#apart) | whether the members of a union each lie at bytes of their own in an address space, as those of one that states cases do where the space's rules place them apart |
| [`alike`](#alike) | whether two address spaces lay a type out alike, byte for byte, so one copy of its bytes moves it between them: they keep the same rules, or the type holds no union that only one of them places apart |
| [`offsets`](#offsets) | the byte offset of every member of a structure, in one walk |
| [`stride`](#stride) | the bytes from one element of an array, sized or run-time, to the next |
| [`memory`](#memory) | the memory an address space's pointers reach, as its row states it, none for a space the target holds no row of |
| [`passed`](#passed) | what a call's passing of a pointer into an address space costs, as its row states it (`capability.Passing`), none for a space the target holds no row of |
| [`address`](#address) | the address a pointer into an address space is under the build: the size and alignment the target states it at, none where the pointer has no representation in memory, as a logical one or a modelled one under a model its row lists none for, and refused where the target states neither |
| [`address_bits`](#address_bits) | the width in bits of an address into an address space under the build, the one width every pass reads an address as a number at: the size of the address (`address`), none where the pointer has no representation in memory, and refused where the target states neither or states an address of no bytes |
| [`block_align`](#block_align) | the alignment the rules of a block place a type at wherever in the memory it is, the one `breaks` refuses a layout for breaking, and so what an access through a pointer to the type may state it holds: its base, extended or scalar alignment (`ruled_align`), but under relaxed layout with the base or extended alignment a vector's lane where it is under 16 bytes, which may sit at any multiple of its lane within one 16 byte line, and 16 where it is not, which starts one |
| [`breaks`](#breaks) | the first place the layout of a type in a space breaks the rules of a block (vulkan, "offset and stride assignment"): each member at a multiple of its alignment (`block_align`) and past the end of the member before it, and past the next multiple of that member's alignment where it is an array or a structure, a vector member under relaxed layout with the base or extended alignment within one 16 byte line where it spans no more, and an array's stride a multiple of the array's alignment |
| [`words`](#words) | the width of the words an integer is held in where memory has no scalar of its width: the target's widest arithmetic, which the wide legalisation splits a wider integer into, low word first |
| [`held`](#held) | the type a union is held as where memory has no unions, as vulkan's: its largest member in a space, the first of those alike, or for one that states cases, each of whose members is read as itself, its one member or the integers of one width every scalar of its members is whole numbers of (`grain`), an array of them where they are more than one |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_BUILD` | `opt[*masc.core.state.Context]` | `opt[*core_state.Context].none{...}` | no build, as a layout reads where no family opened one, under which only the vector registers every build holds are met |

## Types

### Layout

```mach
pub rec Layout {
    target: *Target;
    types:  *mirl.ir.type.table.Table;
    ctx:    opt[*masc.core.state.Context];
}
```

the types of one table laid out for one target and build

| Field | Type | |
| :--- | :--- | :--- |
| `target` | `*Target` | the target |
| `types` | `*mirl.ir.type.table.Table` | the type table, a module's or one of its own |
| `ctx` | `opt[*masc.core.state.Context]` | the context the build's selection opened, none when it has none, which the conditions of the target's vector registers and addressing models are read against |

### Alignment

```mach
pub tag Alignment: u8 {
    base;
    extended;
    scalar;
}
```

the alignment vulkan holds a member of a block, or of the memory a buffer
reference reaches, to (vulkan, "offset and stride assignment")

| Case | Payload | |
| :--- | :--- | :--- |
| `base` |  | the base alignment, std430's |
| `extended` |  | the extended alignment, std140's and a uniform block's where the host states no uniformBufferStandardLayout: the base alignment, with an array's and a structure's rounded up to 16 |
| `scalar` |  | the scalar alignment, every block's where the target holds scalarBlockLayout: a scalar at its size, a vector at its lane's, an array at its element's and a structure at its strictest member's |

### Block

```mach
pub rec Block {
    alignment: Alignment;
    relaxed:   bool;
}
```

the rules vulkan holds the memory of a block, or the memory a buffer
reference reaches, to

| Field | Type | |
| :--- | :--- | :--- |
| `alignment` | `Alignment` | the alignment each member is held to |
| `relaxed` | `bool` | relaxed block layout, where the host states it, as vulkan 1.1 and later do: a vector member at its lane's alignment, kept from straddling a 16 byte line. the scalar alignment already places a vector at its lane's and keeps none from straddling, so it reads no relaxed layout |

### Broken

```mach
pub rec Broken {
    offset: u64;
    placed: u64;
}
```

how a layout breaks a block's rules: the byte it places a member or an
element at, and where the rules would

## Functions

### of

```mach
pub fun of(target: *Target, types: *mirl.ir.type.table.Table, ctx: opt[*masc.core.state.Context]) Layout
```

the layout of a module's types for a target under a build's context

### extent

```mach
pub fun extent(l: *Layout, ty: Type, space: u32) res[Extent, Error]
```

the size and alignment of a type

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `space` | the address space whose rules it is laid out by |
| **returns** | its extent, or why it has none in that space on this target |

### size

```mach
pub fun size(l: *Layout, ty: Type, space: u32) res[u64, Error]
```

the size in bytes of a type in an address space

### align

```mach
pub fun align(l: *Layout, ty: Type, space: u32) res[u64, Error]
```

the alignment in bytes of a type in an address space

### natural

```mach
pub fun natural(l: *Layout, ty: Type, space: u32) res[u64, Error]
```

the alignment a type's members give it, before any alignment an aggregate states for itself is applied (aapcs64,
"composite types", the natural alignment): a structure's or a union's strictest member's, each at the alignment of its
own type with what that states, and 1 where it is packed. any other type's is its alignment

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `space` | the address space whose rules it is laid out by |
| **returns** | its natural alignment in bytes, or why the type has none in that space on this target |

### offset

```mach
pub fun offset(l: *Layout, ty: Type, space: u32, member: u32) res[u64, Error]
```

the byte offset of a member of a structure or union

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the structure or union |
| `space` | the address space whose rules it is laid out by |
| `member` | the member's index |
| **returns** | its offset, answered only when the whole type lays out |

### apart

```mach
pub fun apart(l: *Layout, ty: Type, space: u32) bool
```

whether the members of a union each lie at bytes of their own in an address space, as those of one that states cases
do where the space's rules place them apart

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `space` | the address space |
| **returns** | true for such a union, false for any other type and for a space the target has no rules of |

### alike

```mach
pub fun alike(l: *Layout, ty: Type, a: u32, b: u32) bool
```

whether two address spaces lay a type out alike, byte for byte, so one copy of its bytes moves it between them: they
keep the same rules, or the type holds no union that only one of them places apart

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `a` | one space |
| `b` | the other |
| **returns** | false too where the target has no rules of either |

### offsets

```mach
pub fun offsets(l: *Layout, ty: Type, space: u32, out: *u64) err[Error]
```

the byte offset of every member of a structure, in one walk

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the structure |
| `space` | the address space whose rules it is laid out by |
| `out` | room for one offset per member |
| **returns** | ok when the whole type lays out, or why it does not |

### stride

```mach
pub fun stride(l: *Layout, ty: Type, space: u32) res[u64, Error]
```

the bytes from one element of an array, sized or run-time, to the next

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the array |
| `space` | the address space whose rules it is laid out by |
| **returns** | its stride, stated or placed by the rules, answered only when the whole type lays out |

### memory

```mach
pub fun memory(l: *Layout, space: u32) opt[u32]
```

the memory an address space's pointers reach, as its row states it, none
for a space the target holds no row of

### passed

```mach
pub fun passed(l: *Layout, space: u32, whole: bool) opt[Cost]
```

what a call's passing of a pointer into an address space costs, as its row
states it (`capability.Passing`), none for a space the target holds no row of

| Parameter | |
| :--- | :--- |
| `whole` | the pointer is a whole object or a parameter passed on, where any other is part of one or made another way |

### address

```mach
pub fun address(l: *Layout, space: u32) res[opt[Scalar], Error]
```

the address a pointer into an address space is under the build: the size and alignment the target states it at,
none where the pointer has no representation in memory, as a logical one or a modelled one under a model its row
lists none for, and refused where the target states neither

### address_bits

```mach
pub fun address_bits(l: *Layout, space: u32) res[opt[u32], Error]
```

the width in bits of an address into an address space under the build, the one width every pass reads an address
as a number at: the size of the address (`address`), none where the pointer has no representation in memory, and
refused where the target states neither or states an address of no bytes

### block_align

```mach
pub fun block_align(l: *Layout, ty: Type, space: u32, r: Block) res[u64, Error]
```

the alignment the rules of a block place a type at wherever in the memory it
is, the one `breaks` refuses a layout for breaking, and so what an access
through a pointer to the type may state it holds: its base, extended or
scalar alignment (`ruled_align`), but under relaxed layout with the base or
extended alignment a vector's lane where it is under 16 bytes, which may sit
at any multiple of its lane within one 16 byte line, and 16 where it is not,
which starts one

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `space` | the space it is laid out in, whose sizes choose the member a union is held as |
| `r` | the rules |
| **returns** | the alignment, or why vulkan has none for the type |

### breaks

```mach
pub fun breaks(l: *Layout, ty: Type, space: u32, r: Block) res[opt[Broken], Error]
```

the first place the layout of a type in a space breaks the rules of a block
(vulkan, "offset and stride assignment"): each member at a multiple of its
alignment (`block_align`) and past the end of the member before it, and past
the next multiple of that member's alignment where it is an array or a
structure, a vector member under relaxed layout with the base or extended
alignment within one 16 byte line where it spans no more, and an array's
stride a multiple of the array's alignment. a union is checked as the type
it is held as (`held`) and a wide integer as the array of its words, as
memory without either holds them

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the type |
| `space` | the space whose layout is checked, the one the memory's pointers point into |
| `r` | the rules |
| **returns** | where it first breaks them from the type's start, none where it keeps them, or why it has no layout or vulkan no alignment for a part of it |

### words

```mach
pub fun words(l: *Layout, width: u32) opt[u32]
```

the width of the words an integer is held in where memory has no scalar of
its width: the target's widest arithmetic, which the wide legalisation
splits a wider integer into, low word first. none for an integer that
arithmetic holds, or one no number of its words makes

### held

```mach
pub fun held(l: *Layout, ty: Type, space: u32) res[opt[Type], Error]
```

the type a union is held as where memory has no unions, as vulkan's: its
largest member in a space, the first of those alike, or for one that states
cases, each of whose members is read as itself, its one member or the
integers of one width every scalar of its members is whole numbers of
(`grain`), an array of them where they are more than one

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the union |
| `space` | the space whose layout places its members |
| **returns** | the type, none for a union of no members, or why a member has no size or the type is no union |

