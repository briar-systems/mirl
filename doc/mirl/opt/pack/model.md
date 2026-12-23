[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **model**

# mirl.opt.pack.model

the group a visit takes, its tree and the questions shared by its parts

Source: [`src/opt/pack/model.mach`](../../../../src/opt/pack/model.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Seat`](#seat) | `rec` | a store a group may take |
| [`Form`](#form) | `tag` | how a node makes its lanes |
| [`Node`](#node) | `rec` | one node of a tree |
| [`Work`](#work) | `rec` | one visit |

| Functions | |
| :--- | :--- |
| [`least`](#least) | the lesser of two numbers |
| [`alloc`](#alloc) | the refusal of an allocation |
| [`stated`](#stated) | the alignment an access states |
| [`scalar_bytes`](#scalar_bytes) | the bytes of a scalar integer or float type whose bits fill them |
| [`plain_place`](#plain_place) | where a plain access writes or reads |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WINDOW` | `usize` | `64` | how far apart in a block's list of candidate stores two stores of one group may stand |
| `NODES` | `usize` | `32` | the most nodes one tree holds |

## Types

### Seat

```mach
pub rec Seat {
    at:    Instruction;
    place: Place;
    ty:    Type;
    size:  u64;
    taken: bool;
}
```

a store a group may take

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the store |
| `place` | `Place` | where it writes |
| `ty` | `Type` | the type it stores |
| `size` | `u64` | that type's bytes |
| `taken` | `bool` | a group took it |

### Form

```mach
pub tag Form: u8 {
    load:  Instruction;
    op:    Instruction;
    splat: Value;
    gather;
}
```

how a node makes its lanes

| Case | Payload | |
| :--- | :--- | :--- |
| `load` | `Instruction` | one vector load of the lanes' loads, by the first lane's load |
| `op` | `Instruction` | the lanes' operation, by the first lane's instruction |
| `splat` | `Value` | this one value in every lane |
| `gather` |  | the lanes' values built into a vector |

### Node

```mach
pub rec Node {
    form:     Form;
    lanes:    *Value;
    operands: [2]usize;
    arity:    usize;
    made:     Value;
}
```

one node of a tree

| Field | Type | |
| :--- | :--- | :--- |
| `form` | `Form` | how it makes its lanes |
| `lanes` | `*Value` | the scalar each lane stands for, `count` of the group's |
| `operands` | `[2]usize` | the node of each operand of an operation |
| `arity` | `usize` | how many operands it reads |
| `made` | `Value` | the vector made of it |

### Work

```mach
pub rec Work {
    c:       *Context;
    f:       Function;
    moves:   bool;
    site:    Site;
    mem:     *Memory;
    a:       *std.allocator.Allocator;
    nodes:   std.collections.vector.Vector[Node];
    count:   u32;
    lane:    Type;
    taken:   std.collections.vector.Vector[Instruction];
    ranks:   Slice[u32];
    changed: bool;
}
```

one visit

| Field | Type | |
| :--- | :--- | :--- |
| `c` | `*Context` | the run |
| `f` | `Function` | the function |
| `moves` | `bool` | the groups sought are moves of bytes, a run of loads stored as they were, and else those that compute |
| `site` | `Site` | the function being rewritten |
| `mem` | `*Memory` | its memory analysis |
| `a` | `*std.allocator.Allocator` | storage for one group, given back after it |
| `nodes` | `std.collections.vector.Vector[Node]` | the nodes of the group's tree, its root first and every node ahead of the nodes below it |
| `count` | `u32` | the group's lanes |
| `lane` | `Type` | their type |
| `taken` | `std.collections.vector.Vector[Instruction]` | the instructions the group stands for |
| `ranks` | `Slice[u32]` | by instruction, its place in the order of the block being visited, of those the function held before the pass |
| `changed` | `bool` | a group was taken |

## Functions

### least

```mach
pub fun least(a: u64, b: u64) u64
```

the lesser of two numbers

| Parameter | |
| :--- | :--- |
| `a` | one |
| `b` | the other |
| **returns** | the lesser |

### alloc

```mach
pub fun alloc(e: std.allocator.Error) mirl.pass.refusal.Error
```

the refusal of an allocation

| Parameter | |
| :--- | :--- |
| `e` | the allocator's refusal |
| **returns** | the pass's |

### stated

```mach
pub fun stated(w: *Work, i: Instruction, ty: Type) u64
```

the alignment an access states

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `i` | the access |
| `ty` | the type it accesses |
| **returns** | its stated alignment, the type's own where it states none |

### scalar_bytes

```mach
pub fun scalar_bytes(w: *Work, ty: Type) opt[u64]
```

the bytes of a scalar integer or float type whose bits fill them

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `ty` | the type |
| **returns** | the bytes, none for any other type |

### plain_place

```mach
pub fun plain_place(w: *Work, i: Instruction, size: u64) res[opt[Place], mirl.pass.refusal.Error]
```

where a plain access writes or reads

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `i` | the access |
| `size` | the bytes it must cover |
| **returns** | its one sized place of that size, none where it is volatile, kept, coherent or ordered, goes through no address or covers other bytes, or why the memory analysis refused |

