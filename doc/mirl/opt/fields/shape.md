[mirl](../../README.md) / [opt](../README.md) / [fields](README.md) / **shape**

# mirl.opt.fields.shape

the shape of a loop the field pass takes: its counted bound, the accesses it moves at a fixed stride each trip, the
loads at addresses it does not define that a store of it may touch, and the values a guard ahead of it may form as
the loop does (doc/analysis/fields.md)

Source: [`src/opt/fields/shape.mach`](../../../../src/opt/fields/shape.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Run`](#run) | `rec` | the pass's run over one function: the analyses it read, valid until it versions a loop, and its scratch storage |
| [`Moving`](#moving) | `rec` | an access at an address the loop moves by the same bytes on every trip: `base` plus `step` times the stepping parameter, plus each term, plus `constant`, the base and the terms values the guard forms as the loop does |
| [`Field`](#field) | `rec` | an access at an address the loop does not define, which touches `size` bytes from `base` plus `low`: the root value its address is built from where the address is that value plus a constant, else the address itself |
| [`Shape`](#shape) | `rec` | a loop it takes |

| Functions | |
| :--- | :--- |
| [`body_of`](#body_of) | the body of the function the run is over |
| [`stands_in`](#stands_in) | whether the loop of a shape defines a value, read from its blocks, as an edit may have dropped the loops |
| [`meets`](#meets) | whether two places may share a byte where the call does not already hold them apart (`memory.owned`), so only the test can |
| [`store_at`](#store_at) | whether an access of the loop is a store |
| [`among`](#among) | whether an instruction is one of some accesses |
| [`shape`](#shape-1) | the shape of a loop: its counted bound, the accesses it moves, the loads a store of it may touch at addresses it does not define, and every value the guard forms as the loop does (doc/analysis/fields.md) |
| [`contains`](#contains) | whether an instruction, or a block, is one of some |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `GROWTH` | `usize` | `64` | the most instructions a loop it copies holds |

## Types

### Run

```mach
pub rec Run {
    c:       *Context;
    f:       Function;
    l:       *Loops;
    ind:     *Inductions;
    mem:     *Memory;
    scratch: *std.allocator.Allocator;
}
```

the pass's run over one function: the analyses it read, valid until it versions a loop, and its scratch storage

| Field | Type | |
| :--- | :--- | :--- |
| `c` | `*Context` | the pass context |
| `f` | `Function` | the function |
| `l` | `*Loops` | its loops |
| `ind` | `*Inductions` | their inductions |
| `mem` | `*Memory` | its memory effects |
| `scratch` | `*std.allocator.Allocator` | storage given back each time the analyses are read again |

### Moving

```mach
pub rec Moving {
    at:       Instruction;
    base:     Value;
    step:     i64;
    terms:    std.collections.vector.Vector[Term];
    constant: i64;
    size:     u64;
    place:    Place;
}
```

an access at an address the loop moves by the same bytes on every trip: `base` plus `step` times the stepping
parameter, plus each term, plus `constant`, the base and the terms values the guard forms as the loop does

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the access |
| `base` | `Value` | the root value its address is built from |
| `step` | `i64` | the bytes it moves by on each trip, more than zero |
| `terms` | `std.collections.vector.Vector[Term]` | the values it adds that the loop does not move |
| `constant` | `i64` | the constant it adds |
| `size` | `u64` | the bytes it touches |
| `place` | `Place` | where it lands, as the memory analysis reads it |

### Field

```mach
pub rec Field {
    at:    Instruction;
    base:  Value;
    low:   i64;
    size:  u64;
    place: Place;
}
```

an access at an address the loop does not define, which touches `size` bytes from `base` plus `low`: the root value
its address is built from where the address is that value plus a constant, else the address itself. `place` is where
it lands, as the memory analysis reads it

### Shape

```mach
pub rec Shape {
    n:       u32;
    head:    Block;
    into:    Block;
    word:    Type;
    bits:    u32;
    counter: Type;
    iv:      Value;
    start:   Value;
    bound:   Value;
    formers: std.collections.vector.Vector[Instruction];
    stores:  std.collections.vector.Vector[Moving];
    fixed:   std.collections.vector.Vector[Field];
    fields:  std.collections.vector.Vector[Field];
    held:    std.collections.vector.Vector[Field];
    near:    std.collections.vector.Vector[Moving];
    chain:   std.collections.vector.Vector[Block];
    body:    std.collections.vector.Vector[Block];
}
```

a loop it takes

| Field | Type | |
| :--- | :--- | :--- |
| `n` | `u32` | the loop |
| `head` | `Block` | its header |
| `into` | `Block` | the block of the loop the header enters |
| `word` | `Type` | the integer the guard reads every run's addresses as, as wide as an address of the space they are in, which `bits` states and every run's access is in a space of |
| `bits` | `u32` | that width, 0 until the shape reads the first access a run is formed of |
| `counter` | `Type` | the type of the stepping parameter, which the loop's unsigned compare keeps from wrapping before the bound, so a run zero extends one narrower than the word |
| `iv` | `Value` | the stepping parameter |
| `start` | `Value` | the value the edge into the header passes the parameter |
| `bound` | `Value` | the value the parameter is compared below |
| `formers` | `std.collections.vector.Vector[Instruction]` | the loads of the loop the bound and the values of every run are formed from |
| `stores` | `std.collections.vector.Vector[Moving]` | the stores the loop moves |
| `fixed` | `std.collections.vector.Vector[Field]` | the stores at addresses the loop does not define, and the loads of their roots a store may touch |
| `fields` | `std.collections.vector.Vector[Field]` | the loads at addresses the loop does not define that a store may touch, of roots no fixed store has, whose root no loop around this one defines |
| `held` | `std.collections.vector.Vector[Field]` | the formers a store may touch that are no field, since a loop around this one defines their root |
| `near` | `std.collections.vector.Vector[Moving]` | the accesses the loop moves that may touch a fixed access |
| `chain` | `std.collections.vector.Vector[Block]` | the blocks every trip runs from the start of the header on, the block it enters, then each block that one edge of the one before enters alone |
| `body` | `std.collections.vector.Vector[Block]` | the blocks of the loop, which versioning reads in place of the loops it drops once it adds a block |

## Functions

### body_of

```mach
pub fun body_of(x: *Run) *Body
```

the body of the function the run is over

| Parameter | |
| :--- | :--- |
| `x` | the run |
| **returns** | its body |

### stands_in

```mach
pub fun stands_in(x: *Run, s: *Shape, v: Value) bool
```

whether the loop of a shape defines a value, read from its blocks, as an edit may have dropped the loops

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `s` | the shape |
| `v` | the value |
| **returns** | whether one of its blocks defines it |

### meets

```mach
pub fun meets(x: *Run, p: Place, q: Place) bool
```

whether two places may share a byte where the call does not already hold them apart (`memory.owned`), so only the test
can

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `p` | a place |
| `q` | the other |
| **returns** | whether they may |

### store_at

```mach
pub fun store_at(x: *Run, i: Instruction) bool
```

whether an access of the loop is a store

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `i` | the access |
| **returns** | whether it stores |

### among

```mach
pub fun among(of: *std.collections.vector.Vector[Field], i: Instruction) bool
```

whether an instruction is one of some accesses

| Parameter | |
| :--- | :--- |
| `of` | the accesses |
| `i` | the instruction |
| **returns** | whether one of them is at it |

### shape

```mach
pub fun shape(x: *Run, n: u32) res[opt[Shape], mirl.pass.refusal.Error]
```

the shape of a loop: its counted bound, the accesses it moves, the loads a store of it may touch at addresses it
does not define, and every value the guard forms as the loop does (doc/analysis/fields.md)

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function, its analyses as read before any edit |
| `n` | the loop |
| **returns** | the shape, none where the pass does not take the loop, or the allocator's refusal |

### contains

```mach
pub fun contains(v: *std.collections.vector.Vector[u32], i: u32) bool
```

whether an instruction, or a block, is one of some

| Parameter | |
| :--- | :--- |
| `v` | them |
| `i` | the one looked for |
| **returns** | whether it is among them |

