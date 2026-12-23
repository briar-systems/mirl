[mirl](../../README.md) / [legal](../README.md) / [abi](README.md) / **passage**

# mirl.legal.abi.passage

where a signature's values travel under the row it names

the query every call, entry and return is lowered through, which a target
that states a signature asks too: the pieces of each value, which values
arrive with no memory between, and a store that places each signature once
under one layout.

Source: [`src/legal/abi/passage.mach`](../../../../src/legal/abi/passage.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.target.abi.call`](../../target/abi/call.md), [`mirl.target.abi.carry`](../../target/abi/carry.md).

| Type | | |
| :--- | :--- | :--- |
| [`Passage`](#passage) | `rec` | where a signature's values travel, as the row it names places them |
| [`Direct`](#direct) | `rec` | which values of a signature arrive with no memory between, at the entry for an argument and after the call for a result: one by value whose type is made of leaves (mirl.legal.leaves), each of which lies whole in one of its pieces, every piece of at most a word and fixed, in a general register or a stack or operand place as an integer, or in a float or vector register as a float of a format the build holds |
| [`Error`](#error) | `tag` | why a signature was not placed |
| [`Passages`](#passages) | `rec` | the passages of one layout's signatures under a build, each placed once |

| Functions | |
| :--- | :--- |
| [`kind_under`](#kind_under) | the kind of register a place is in under a row |
| [`carried`](#carried) | the scalar or vector member of a value that lies at an offset with a size, found through its structures, unions and arrays, none when no one member does: under stack evaluation an operand is one of the machine's own values, so a piece carrying such a member whole travels as that member's type, as wasm's basic c abi passes a struct of one float as an f32 and of one vector as a v128 |
| [`placement`](#placement) | place a signature's arguments and results under the row it names, the one classification of a call, an entry or a return |
| [`holding`](#holding) | the piece of a value that holds the bytes at an offset with a size whole, by its index in the assignment |
| [`dnit`](#dnit) | give back a passage's storage |
| [`passages`](#passages-1) | no passages yet of a layout's signatures under a build |
| [`forget`](#forget) | give back every passage's storage |
| [`passage`](#passage-1) | where a signature's values travel when a call names a count of them, placed the first time it is asked and read from then on |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WORD` | `u64` | `8` | the widest access a copy makes, in bytes |

## Types

### Passage

```mach
pub rec Passage {
    row:        *Resolved;
    assignment: Assignment;
    named:      Named;
    align:      u64;
    direct:     Direct;
}
```

where a signature's values travel, as the row it names places them. the
abi legalisation lowers every call, entry and return through this query, so
a front end that asks it reads the placement the pass makes

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*Resolved` | the resolved row the signature names |
| `assignment` | `Assignment` | each argument's and result's passing and pieces, the piece the address of a result by reference travels in, and the bytes of the outgoing argument area the arguments take |
| `named` | `Named` | how many of the arguments are named, the rest placed as the row places unnamed values |
| `align` | `u64` | the stack's alignment at a call under the build (`convention.call_align`), 0 for a row with no stack in memory |
| `direct` | `Direct` | which arguments and results arrive with no memory between |

### Direct

```mach
pub rec Direct {
    arguments: Vector[bool];
    results:   Vector[bool];
}
```

which values of a signature arrive with no memory between, at the entry for
an argument and after the call for a result: one by value whose type is made
of leaves (mirl.legal.leaves), each of which lies whole in one of its pieces,
every piece of at most a word and fixed, in a general register or a stack or
operand place as an integer, or in a float or vector register as a float of
a format the build holds. the pass builds such a value from its pieces by
`insert`, and where it travels out forms each piece from its leaves, unless
it is loaded from memory, which reads a piece in one load. a value marked
secret takes the memory path, whatever the signature says

| Field | Type | |
| :--- | :--- | :--- |
| `arguments` | `Vector[bool]` | one per argument, in order |
| `results` | `Vector[bool]` | one per result, in order |

### Error

```mach
pub tag Error: u8 {
    signature: mirl.ir.type.table.Error;
    row:       opt[Calling];
    classify:  mirl.target.abi.call.Error;
    carry:     mirl.target.abi.carry.Error;
}
```

why a signature was not placed

| Case | Payload | |
| :--- | :--- | :--- |
| `signature` | `mirl.ir.type.table.Error` | the type is no function type of the layout's table |
| `row` | `opt[Calling]` | the signature names a convention row the target does not state, none for the default |
| `classify` | `mirl.target.abi.call.Error` | the row refused to classify it, or the target carries no row |
| `carry` | `mirl.target.abi.carry.Error` | the carrier of a vector of conditions it passes could not be read |

### Passages

```mach
pub rec Passages {
    a:         *std.allocator.Allocator;
    b:         *Build;
    l:         *Layout;
    described: mirl.target.abi.call.Described;
    index:     std.collections.map.Map[u64, u32];
    placed:    Vector[Passage];
}
```

the passages of one layout's signatures under a build, each placed once. a
passage is a function of its signature, its named count, the build's rows
and the layout alone, and an interned type never changes, so each stands as
long as the layout it was placed through

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator the passages' storage comes from |
| `b` | `*Build` | the build, whose resolved rows classify |
| `l` | `*Layout` | the layout of the module the signatures are in |
| `described` | `mirl.target.abi.call.Described` | the type view of every type the signatures name |
| `index` | `std.collections.map.Map[u64, u32]` | each placed signature and named count, by its key, to its passage |
| `placed` | `Vector[Passage]` | the passages, owned until `forget` |

## Functions

### kind_under

```mach
pub fun kind_under(row: *Resolved, p: Place) opt[masc.core.register.Kind]
```

the kind of register a place is in under a row

| Parameter | |
| :--- | :--- |
| `row` | the resolved row |
| `p` | the place |
| **returns** | the kind, or none |

### carried

```mach
pub fun carried(l: *Layout, ty: Type, offset: u64, size: u64) opt[Type]
```

the scalar or vector member of a value that lies at an offset with a size,
found through its structures, unions and arrays, none when no one member does:
under stack evaluation an operand is one of the machine's own values, so a
piece carrying such a member whole travels as that member's type, as wasm's
basic c abi passes a struct of one float as an f32 and of one vector as a v128

| Parameter | |
| :--- | :--- |
| `l` | the layout |
| `ty` | the value's type |
| `offset` | the bytes into the value the piece starts at |
| `size` | the bytes it carries |

### placement

```mach
pub fun placement(a: *std.allocator.Allocator, b: *Build, l: *Layout, signature: Type) res[Passage, Error]
```

place a signature's arguments and results under the row it names, the one
classification of a call, an entry or a return

| Parameter | |
| :--- | :--- |
| `a` | the allocator the passage's storage comes from |
| `b` | the build, whose resolved rows classify |
| `l` | the layout of the module the signature is in |
| `signature` | the function type |
| **returns** | the passage, given back with `dnit`, or why it was not placed |

### holding

```mach
pub fun holding(asg: *Assignment, passed: Passed, offset: u64, size: u64) opt[u32]
```

the piece of a value that holds the bytes at an offset with a size whole,
by its index in the assignment

| Parameter | |
| :--- | :--- |
| `asg` | the assignment its pieces are in |
| `passed` | how the value travels |
| `offset` | the bytes into the value they start at |
| `size` | how many they are |
| **returns** | the piece's index, or none |

### dnit

```mach
pub fun dnit(p: *Passage) err[std.allocator.Error]
```

give back a passage's storage

| Parameter | |
| :--- | :--- |
| `p` | the passage |
| **returns** | nothing, or why its storage was not given back |

### passages

```mach
pub fun passages(a: *std.allocator.Allocator, b: *Build, l: *Layout) Passages
```

no passages yet of a layout's signatures under a build

| Parameter | |
| :--- | :--- |
| `a` | the allocator the passages' storage comes from |
| `b` | the build, whose resolved rows classify |
| `l` | the layout of the module the signatures are in |
| **returns** | the empty store, given back with `forget` |

### forget

```mach
pub fun forget(p: *Passages) err[std.allocator.Error]
```

give back every passage's storage

| Parameter | |
| :--- | :--- |
| `p` | the store |
| **returns** | nothing, or why storage was not given back |

### passage

```mach
pub fun passage(p: *Passages, signature: Type, named: Named) res[Passage, Error]
```

where a signature's values travel when a call names a count of them, placed
the first time it is asked and read from then on. the passage stays owned by
the store, so it is never released by the caller

| Parameter | |
| :--- | :--- |
| `p` | the store |
| `signature` | the function type |
| `named` | how many of its arguments the call names, `all` for an entry |
| **returns** | the passage, or why it was not placed |

