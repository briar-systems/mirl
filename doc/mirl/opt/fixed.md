[mirl](../README.md) / [opt](README.md) / **fixed**

# mirl.opt.fixed

reads of fixed globals: where an address lands in a global the program never writes, and the constant its initial
value holds there

a global is fixed when it is constant, defined by the module with an initial value, not thread-local and replaced
by nothing outside it (`mirl.ir.module.fixed`), so every read of it at run time reads its initial value. an address
lands in one at a fixed offset when it is the global's address constant moved by steps of known distance
(`mirl.target.steps`), at the width of the pointer. a member an `extract` takes of an aggregate a load gave lands at
the load's offset plus the member's.

what a read gives is the bytes of the initial value at that offset, laid out by the target's data layout in the
architecture's byte order (`mirl.target.data`), read back at the type read: a number, or a vector of numbers whose
lanes fill their bytes, from its bytes, and a pointer from an address the image holds exactly there, of the
pointer's width, as a table of functions holds them. a read is refused, and the load stays, where it is wider than
64 bytes, where any byte lies outside the global, where an address or a distance between symbols reaches a byte a
number would read, where the global's bytes there may be secret (`mirl.ir.global.overlaps`), whose run-time value is
no fact of the program text, where the address is in a space with no representation in memory, whose offsets are
positions, and where the initial value holds a specialization constant, whose value its consumer sets.

Source: [`src/opt/fixed.mach`](../../../src/opt/fixed.mach)

Uses types from [`mirl.fold.record`](../fold/record.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`At`](#at) | `rec` | where an address lands in a fixed global |
| [`Reader`](#reader) | `rec` | what a read is made against |

| Functions | |
| :--- | :--- |
| [`at`](#at-1) | where an address lands in a fixed global: the steps that form it (`mirl.target.steps`) start from the global's address constant and each moves it by a known distance, and that constant's own offset wraps with them |
| [`read_at`](#read_at) | where a load of a fixed global, or a member an `extract` takes of the aggregate one gave, reads, and the type it reads there, none for any other instruction |
| [`probe`](#probe) | read a number or vector of numbers without making an IR value |
| [`read`](#read) | the constant of type `ty` a fixed global's initial value holds where `a` lands, as a value of the function that instruction `at` may read in place of its result, none where the read is refused |

---

## Types

### At

```mach
pub rec At {
    global: Global;
    offset: i64;
    space:  u32;
    bits:   u32;
}
```

where an address lands in a fixed global

| Field | Type | |
| :--- | :--- | :--- |
| `global` | `Global` | the global |
| `offset` | `i64` | the byte it lands at, from the global's start |
| `space` | `u32` | the address space of the address |
| `bits` | `u32` | the width at which its offsets wrap |

### Reader

```mach
pub rec Reader {
    m:       *Module;
    f:       Function;
    b:       *Body;
    l:       *Layout;
    order:   std.encoding.binary.Order;
    scratch: *std.allocator.Allocator;
}
```

what a read is made against

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `f` | `Function` | the function the read stands in |
| `b` | `*Body` | its body |
| `l` | `*Layout` | the layout of the module's types for the target |
| `order` | `std.encoding.binary.Order` | the architecture's byte order |
| `scratch` | `*std.allocator.Allocator` | storage for one read, the caller's to reset |

## Functions

### at

```mach
pub fun at(r: *Reader, v: Value) opt[At]
```

where an address lands in a fixed global: the steps that form it (`mirl.target.steps`) start from the global's address
constant and each moves it by a known distance, and that constant's own offset wraps with them

| Parameter | |
| :--- | :--- |
| `r` | the reader |
| `v` | the address |
| **returns** | where it lands, none where its root is no address of a fixed global, a step moves it by an amount not known, or its space has no representation in memory, whose offsets are positions and no bytes of an image |

### read_at

```mach
pub fun read_at(r: *Reader, d: *InstructionData, ty: *Type) opt[At]
```

where a load of a fixed global, or a member an `extract` takes of the aggregate one gave, reads, and the type it
reads there, none for any other instruction. the load is neither volatile nor kept

### probe

```mach
pub fun probe(r: *Reader, a: At, ty: Type) res[opt[mirl.fold.record.Value], mirl.pass.refusal.Error]
```

read a number or vector of numbers without making an IR value. the caller proves the address and that the
access is plain. a relocation touching any byte rules the read out

| Parameter | |
| :--- | :--- |
| `r` | the reader |
| `a` | a position derived from `at`, with any further steps taken at its address width |
| `ty` | the type read |
| **returns** | the number in the reader's scratch storage, none where the read is refused, or the failure |

### read

```mach
pub fun read(r: *Reader, a: At, ty: Type, at: Instruction) res[opt[Value], mirl.pass.refusal.Error]
```

the constant of type `ty` a fixed global's initial value holds where `a` lands, as a value of the function that
instruction `at` may read in place of its result, none where the read is refused

