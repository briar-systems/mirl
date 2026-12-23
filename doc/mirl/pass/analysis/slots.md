[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **slots**

# mirl.pass.analysis.slots

the slots analysis: what each stack slot of a function is, the one rule every reader of a slot's facts takes

it is two analyses, the second reading the first. the addresses (`Addresses`) say per alloca whether the slot
escapes, whether a secret offset moves its address and whether a kept or volatile access touches it. they are read
from the operands and edge arguments of the instructions the body places, their opcodes, flags and the values they
name alone, so they do not change when an instruction moves between blocks or when an edge enters a block of its
own, and never read the graph. the slots (`Slots`) say per alloca the parts its accesses cut it into and whether
some path from the entry reads it before any store writes it, which reads where every access stands and the graph.
the addresses also say whether a slot's address escapes other than as an argument of a `call`, and list each
way it is such an argument (`loans`), from which the memory analysis holds a slot lent only to calls that keep it
within the call as private (`mirl.pass.analysis.memory`).
the analysis cache holds each in a schedule, the memory analysis reads which slots escape, and the constant-time
checks compute both afresh at emission (`mirl.ct.fresh`), so a slot is judged by one rule wherever it is asked about.

a function's walk follows the stores it makes to its own frame, below its
caller's stack pointer, so a read of a slot holds what the function stored
there. three things break that. a slot whose address escapes, as an operand
of anything but a load's or a store's address or the base of a `ptr.add`,
`ptr.member` or `ptr.index`, or as the argument of an edge, may be written by
another party unseen: that slot is escaped, and nothing but the accesses
whose address is formed from it through those moves reaches it while it is
not. a secret offset moving its address is a secret address as any other:
that slot is moved. a read no store reaches on some path from the entry reads
stale stack an earlier frame may have left a secret in, while the walk seeds
no frame memory: that slot is stale. a slot any of the three holds of is not
readable, so a callee reading one may read its caller's secrets, and a
constant-time function whose own frame has a stale slot is refused, as its
walk takes the stale read as public.

the stale part is a backward problem over the graph view, of the bytes of
each slot that is not escaped, in parts: the runs between the first and
last byte of each access whose bytes it knows, so a slot of any size takes
as many parts as its accesses make. an access reaches its slot at a byte
offset where every step moving the address is constant: a `ptr.add` of a
constant, a `ptr.member` at its member's offset or a `ptr.index` of a
constant index at its stride, as the front end and the legalisations that
take an aggregate apart form them. a store writes the bytes of its value's
type there and a load reads the bytes of its result's, a fill of a constant
length writes that many and a copy of one reads that many of its source
before it writes as many of its destination, so a fill a front end makes
before it writes a secret aggregate's members covers the aggregate's padding
(the ir spec's rule that a secret aggregate's padding is zero, mirl#560),
while padding no fill or whole store writes is read stale by a load of the
whole. a load or store that states a frame extent (`mirl.ir.metadata.Extent`)
reads or writes the whole range it states, as each access of the loop the
bulk legalisation makes of a copy or fill stands for the copy or fill: a
load reads every byte of it and a store writes every byte of it before the
loop leaves, which is the statement trusted. a load at an offset not known
reads every byte, a store at one writes none, and a slot of no size the
layout states is written by none. a byte live into the entry is read stale.

a `slot.begin` or `slot.end` of a slot makes its bytes unwritten again, as
its storage may have held another slot's: a read of a byte no store reaches
since the slot's last marker reads stale. in a block, a marker kills every
part of its slot and marks it begun, a read of a begun part written since by
no store is stale where it stands, and a part begun and not written again
by the block's end that is live out of the block is stale. a marker is a
use that keeps its slot's address within the body.

cost: the addresses are one scan of the body's operands and edges, each address traced back through its moves. the
slots are two scans of its accesses, a sort of the cuts, and one backward problem over the graph whose facts are the
parts of every slot (`mirl.ir.cfg.flow`), held as lists, so it grows with the parts each block reads, writes and
holds live, not with the blocks times the parts.

Source: [`src/pass/analysis/slots.mach`](../../../../src/pass/analysis/slots.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Addresses`](#addresses) | `rec` | what the uses of each slot's address say of it, one bit per instruction of the body in each set, set where the instruction is an alloca whose slot is so |
| [`Loan`](#loan) | `rec` | a way a slot's address is an argument of a call, one for all the calls of one callee value that take as many operands, as they give the slot to one parameter of one function |
| [`Slots`](#slots) | `rec` | the slots of one function, one bit per instruction of its body in its set, set where the instruction is an alloca whose slot is so |
| [`Parts`](#parts) | `rec` | the parts of every slot of a body, the first part of each alloca's, their count and its size, by instruction, and the offsets the parts run between |
| [`Access`](#access) | `rec` | one access of a slot, as a value two forms of a body compare by |

| Functions | |
| :--- | :--- |
| [`slot_of`](#slot_of) | the alloca address `v` of body `b` is formed from through moves, none for an address of no alloca of the body |
| [`slot_size`](#slot_size) | the bytes the slot of alloca `slot` of body `b` takes under layout `l`, none where the layout states none |
| [`bytes_of`](#bytes_of) | the bytes a value of type `ty` takes under layout `l` in the slot space, none where the layout states none |
| [`offset_in`](#offset_in) | the byte offset from its slot address `v` of body `b` of `m` is at under layout `l`, as its steps move it (`mirl.target.steps`), none where a step moving it is not constant, it is formed from no alloca or it lies below the slot |
| [`reaches`](#reaches) | whether block `k` of body `b` holds an instruction that reaches a slot (`reaching`) as the body stands |
| [`reached_then`](#reached_then) | whether block `k` reached a slot when the addresses were found, none for a block made since, which held nothing then |
| [`reach`](#reach) | note that block `k` may reach a slot, where instructions that may moved into it since the addresses were found |
| [`stale_at`](#stale_at) | whether the slot of alloca `i` is stale, none for an instruction past those the slots were found over |
| [`addresses`](#addresses-1) | the addresses of function `f` of `m` |
| [`addresses_dnit`](#addresses_dnit) | give back the storage of a function's addresses |
| [`dnit`](#dnit) | give back the storage of a function's slots, not the addresses they were found from |
| [`of`](#of) | the slots of function `f` of `m`, computed afresh over a graph view of its own |
| [`compute`](#compute) | the slots of function `f` of `m` over `g`, the graph view of its body, and `ad`, its addresses, the one compute of the analysis |
| [`escaped`](#escaped) | whether the address of the slot of alloca `i` escapes, so something other than an access formed from it through moves may reach it |
| [`lent`](#lent) | whether the address of the slot of alloca `i` escapes only as an argument of calls (`loans`), so nothing but the accesses formed from it and those calls reach it, where each call keeps it within the call |
| [`loans`](#loans) | the ways the address of the slot of alloca `i` is an argument of calls, so a reader pays for the callees the slot is lent to and not for the calls |
| [`same_loan`](#same_loan) | whether two loans lend one slot one way |
| [`moved`](#moved) | whether a secret offset moves the address of the slot of alloca `i` |
| [`touched`](#touched) | whether a kept or volatile access reaches the slot of alloca `i` |
| [`cuts`](#cuts) | the offsets the parts of the slot of alloca `i` run between, ascending from 0 to its size, part `k` from offset `k` to offset `k + 1`, empty for a slot of no size the layout states, which is one part |
| [`stale`](#stale) | the first alloca of `s` whose slot is stale, by its instruction, none when no slot is |
| [`compare_accesses`](#compare_accesses) | the order of two accesses, by every field, so equal accesses sort together |
| [`accesses_of`](#accesses_of) | every access of `f` to a slot of its own frame, each once per instruction placed in a block, sorted by `compare_accesses`, onto `out` |

---

## Types

### Addresses

```mach
pub rec Addresses {
    count:   u32;
    escaped: std.collections.vector.Vector[u64];
    beyond:  std.collections.vector.Vector[u64];
    loans:   std.collections.vector.Vector[Loan];
    moved:   std.collections.vector.Vector[u64];
    touched: std.collections.vector.Vector[u64];
    blocks:  std.collections.vector.Vector[u64];
    stamp:   Stamp;
    changed: std.collections.vector.Vector[bool];
}
```

what the uses of each slot's address say of it, one bit per instruction of the body in each set, set where the
instruction is an alloca whose slot is so

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | the instructions the body had when they were found, which the sets cover |
| `escaped` | `std.collections.vector.Vector[u64]` | the slots whose address escapes |
| `beyond` | `std.collections.vector.Vector[u64]` | the slots whose address escapes other than as an argument of a `call` |
| `loans` | `std.collections.vector.Vector[Loan]` | each way an escaped slot's address is an argument of a `call`, once however many calls lend it so, in the order of `compare_loans` |
| `moved` | `std.collections.vector.Vector[u64]` | the slots a secret offset moves the address of |
| `touched` | `std.collections.vector.Vector[u64]` | the slots a kept or volatile access reaches |
| `blocks` | `std.collections.vector.Vector[u64]` | one bit per block of the body, set where the block reached a slot (`reaches`) when they were found or instructions that may moved into it since |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |
| `changed` | `std.collections.vector.Vector[bool]` | storage its updates reuse, per block |

### Loan

```mach
pub rec Loan {
    slot:     Instruction;
    callee:   Value;
    operands: u32;
    argument: u32;
    call:     Instruction;
}
```

a way a slot's address is an argument of a call, one for all the calls of one callee value that take as many
operands, as they give the slot to one parameter of one function

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `Instruction` | the alloca |
| `callee` | `Value` | the calls' callee operand |
| `operands` | `u32` | the operands the calls take |
| `argument` | `u32` | the operand that is the slot's address |
| `call` | `Instruction` | the first of the calls |

### Slots

```mach
pub rec Slots {
    words:     u32;
    addresses: *Addresses;
    stale:     std.collections.vector.Vector[u64];
    parts:     Parts;
    stamp:     Stamp;
}
```

the slots of one function, one bit per instruction of its body in its set, set where the instruction is an alloca
whose slot is so

| Field | Type | |
| :--- | :--- | :--- |
| `words` | `u32` | the words of the set |
| `addresses` | `*Addresses` | the addresses the slots were found from, which say which slots escape or move, valid as long as the slots are |
| `stale` | `std.collections.vector.Vector[u64]` | the slots neither escaped nor moved that some path from the entry reads before any store writes them |
| `parts` | `Parts` | the parts each slot's accesses cut it into |
| `stamp` | `Stamp` | the revision it answers for, where the cache checks its reads |

### Parts

```mach
pub rec Parts {
    total: u32;
    first: std.collections.vector.Vector[u32];
    count: std.collections.vector.Vector[u32];
    size:  std.collections.vector.Vector[u64];
    base:  std.collections.vector.Vector[u32];
    cuts:  std.collections.vector.Vector[u64];
}
```

the parts of every slot of a body, the first part of each alloca's, their count and its size, by instruction, and the
offsets the parts run between

| Field | Type | |
| :--- | :--- | :--- |
| `total` | `u32` | how many parts every slot has together |
| `first` | `std.collections.vector.Vector[u32]` | the first part of each alloca |
| `count` | `std.collections.vector.Vector[u32]` | the parts of each alloca, none for any other instruction: one fewer than its cuts, or 1 for a slot of no size the layout states |
| `size` | `std.collections.vector.Vector[u64]` | the bytes of each alloca, 0 where the layout states none |
| `base` | `std.collections.vector.Vector[u32]` | where each alloca's cuts start in `cuts` |
| `cuts` | `std.collections.vector.Vector[u64]` | each alloca's offsets in ascending order, 0, its size and each first and one past the last byte of an access within it, part `k` running from cut `k` to cut `k + 1` |

### Access

```mach
pub rec Access {
    opcode: u32;
    slot:   u32;
    writes: bool;
    known:  bool;
    at:     u64;
    len:    u64;
}
```

one access of a slot, as a value two forms of a body compare by. the structurizer's contract is stated over these
(`mirl.structure.pass`)

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `u32` | the instruction's |
| `slot` | `u32` | the slot's alloca |
| `writes` | `bool` | whether it writes, true of a marker |
| `known` | `bool` | whether the bytes it reaches are known, false for a marker |
| `at` | `u64` | the first of them, from the slot's first, 0 where they are not known |
| `len` | `u64` | how many, 0 where they are not known |

## Functions

### slot_of

```mach
pub fun slot_of(b: *Body, v: Value) opt[Instruction]
```

the alloca address `v` of body `b` is formed from through moves, none for an address of no alloca of the body

### slot_size

```mach
pub fun slot_size(l: *Layout, b: *Body, slot: Instruction) opt[u64]
```

the bytes the slot of alloca `slot` of body `b` takes under layout `l`, none where the layout states none

### bytes_of

```mach
pub fun bytes_of(l: *Layout, ty: Type) opt[u64]
```

the bytes a value of type `ty` takes under layout `l` in the slot space, none where the layout states none

### offset_in

```mach
pub fun offset_in(m: *Module, l: *Layout, b: *Body, v: Value) opt[u64]
```

the byte offset from its slot address `v` of body `b` of `m` is at under layout `l`, as its steps move it
(`mirl.target.steps`), none where a step moving it is not constant, it is formed from no alloca or it lies below
the slot

### reaches

```mach
pub fun reaches(b: *Body, k: u32) bool
```

whether block `k` of body `b` holds an instruction that reaches a slot (`reaching`) as the body stands

### reached_then

```mach
pub fun reached_then(ad: *Addresses, k: u32) bool
```

whether block `k` reached a slot when the addresses were found, none for a block made since, which held nothing then

### reach

```mach
pub fun reach(ad: *Addresses, k: u32) err[std.allocator.Error]
```

note that block `k` may reach a slot, where instructions that may moved into it since the addresses were found

### stale_at

```mach
pub fun stale_at(s: *Slots, i: Instruction) bool
```

whether the slot of alloca `i` is stale, none for an instruction past those the slots were found over

### addresses

```mach
pub fun addresses(a: *std.allocator.Allocator, m: *Module, f: Function) res[Addresses, Error]
```

the addresses of function `f` of `m`

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `m` | the module |
| `f` | the function, which has a body |
| **returns** | its addresses, or why they could not be found |

### addresses_dnit

```mach
pub fun addresses_dnit(ad: *Addresses)
```

give back the storage of a function's addresses

### dnit

```mach
pub fun dnit(s: *Slots)
```

give back the storage of a function's slots, not the addresses they were found from

### of

```mach
pub fun of(a: *std.allocator.Allocator, m: *Module, l: *Layout, f: Function, ad: *Addresses) res[Slots, Error]
```

the slots of function `f` of `m`, computed afresh over a graph view of its own

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `m` | the module |
| `l` | the module's layout, which sizes each slot and access and places each member and element |
| `f` | the function, which has a body |
| `ad` | its addresses, which the slots read for as long as they are held |
| **returns** | its slots, or why they could not be found |

### compute

```mach
pub fun compute(a: *std.allocator.Allocator, m: *Module, l: *Layout, f: Function, g: *Graph, ad: *Addresses) res[Slots, Error]
```

the slots of function `f` of `m` over `g`, the graph view of its body, and `ad`, its addresses, the one compute of
the analysis

### escaped

```mach
pub fun escaped(ad: *Addresses, i: Instruction) bool
```

whether the address of the slot of alloca `i` escapes, so something other than an access formed from it through
moves may reach it. this and the two below answer yes for an instruction past what the sets cover: the cache keeps
the addresses across an edit that adds instructions reaching no slot (`reaches`), and an instruction made since was
never looked at, so nothing may be taken to hold of it

### lent

```mach
pub fun lent(ad: *Addresses, i: Instruction) bool
```

whether the address of the slot of alloca `i` escapes only as an argument of calls (`loans`), so nothing but the
accesses formed from it and those calls reach it, where each call keeps it within the call

### loans

```mach
pub fun loans(ad: *Addresses, i: Instruction) Slice[Loan]
```

the ways the address of the slot of alloca `i` is an argument of calls, so a reader pays for the callees the slot is
lent to and not for the calls

### same_loan

```mach
pub fun same_loan(x: *Loan, y: *Loan) bool
```

whether two loans lend one slot one way

### moved

```mach
pub fun moved(ad: *Addresses, i: Instruction) bool
```

whether a secret offset moves the address of the slot of alloca `i`

### touched

```mach
pub fun touched(ad: *Addresses, i: Instruction) bool
```

whether a kept or volatile access reaches the slot of alloca `i`

### cuts

```mach
pub fun cuts(s: *Slots, i: Instruction) Slice[u64]
```

the offsets the parts of the slot of alloca `i` run between, ascending from 0 to its size, part `k` from offset `k`
to offset `k + 1`, empty for a slot of no size the layout states, which is one part

### stale

```mach
pub fun stale(s: *Slots) opt[u32]
```

the first alloca of `s` whose slot is stale, by its instruction, none when no slot is

### compare_accesses

```mach
pub fun compare_accesses(x: *Access, y: *Access) i64
```

the order of two accesses, by every field, so equal accesses sort together

### accesses_of

```mach
pub fun accesses_of(m: *Module, l: *Layout, f: Function, out: *std.collections.vector.Vector[Access]) err[Error]
```

every access of `f` to a slot of its own frame, each once per instruction placed in a block, sorted by
`compare_accesses`, onto `out`. they are the ones the stale part reads and those it passes over: an access a secret
offset moves, one of a slot that escapes and a store of `unspecified`

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `l` | the layout |
| `f` | the function |
| `out` | where the accesses go, emptied first |
| **returns** | ok, or why the body was not read |

