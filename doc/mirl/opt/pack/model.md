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
| [`Share`](#share) | `rec` | what a store writes as a lane of a group |
| [`Stage`](#stage) | `tag` | how a visit takes the groups that store |
| [`Pace`](#pace) | `rec` | what is known of the length of a loop's trip |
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
| `WINDOW` | `usize` | `64` | how far apart in a block's list of candidate stores two stores of one group may stand, and how many stores ahead of a load are taken to be on their way to memory still |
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
    held:     bool;
}
```

one node of a tree

| Field | Type | |
| :--- | :--- | :--- |
| `form` | `Form` | how it makes its lanes |
| `lanes` | `*Value` | the scalar each lane stands for, `count` of the group's |
| `operands` | `[2]usize` | the node of each operand of an operation |
| `arity` | `usize` | how many operands it reads |
| `made` | `Value` | the vector made of it, once `held` |
| `held` | `bool` | it was made |

### Share

```mach
pub rec Share {
    lane:  u32;
    count: u32;
}
```

what a store writes as a lane of a group

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `u32` | its lane |
| `count` | `u32` | the group's lanes, zero for a store no group takes |

### Stage

```mach
pub tag Stage: u8 {
    hope;
    cut;
    judge;
    make;
}
```

how a visit takes the groups that store

| Case | Payload | |
| :--- | :--- | :--- |
| `hope` |  | noted, as though no vector load waited for a store |
| `cut` |  | noted, each run cut anew into groups whose loads wait for nothing the groups noted before would write |
| `judge` |  | noted, those of the groups noted before, or parts of them, whose loads wait for nothing those would write |
| `make` |  | made |

### Pace

```mach
pub rec Pace {
    loop:  u32;
    short: bool;
}
```

what is known of the length of a loop's trip

| Field | Type | |
| :--- | :--- | :--- |
| `loop` | `u32` | the loop |
| `short` | `bool` | it holds no other loop and makes no call, so its trip takes no longer than its own code |

### Work

```mach
pub rec Work {
    c:       *Context;
    f:       Function;
    moves:   bool;
    site:    Site;
    mem:     *Memory;
    graph:   *Graph;
    loops:   *Loops;
    a:       *std.allocator.Allocator;
    nodes:   std.collections.vector.Vector[Node];
    roots:   *Instruction;
    count:   u32;
    lane:    Type;
    taken:   std.collections.vector.Vector[Instruction];
    ranks:   std.collections.vector.Vector[u32];
    marks:   std.collections.vector.Vector[u32];
    mark:    u32;
    paced:   opt[Pace];
    stage:   Stage;
    shares:  std.collections.vector.Vector[Share];
    judged:  std.collections.vector.Vector[Share];
    groups:  u32;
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
| `graph` | `*Graph` | its blocks and edges |
| `loops` | `*Loops` | its loops |
| `a` | `*std.allocator.Allocator` | storage for one group, given back after it |
| `nodes` | `std.collections.vector.Vector[Node]` | the nodes of the group's tree, its root first |
| `roots` | `*Instruction` | the group's root of each lane, its stores or the long operations it computes, `count` of them |
| `count` | `u32` | the group's lanes |
| `lane` | `Type` | their type |
| `taken` | `std.collections.vector.Vector[Instruction]` | the instructions the group stands for |
| `ranks` | `std.collections.vector.Vector[u32]` | by instruction, its place in the order of the block being visited |
| `marks` | `std.collections.vector.Vector[u32]` | by instruction, `mark` for one that goes past the group's last root (`mirl.opt.pack.late`) |
| `mark` | `u32` | the group's, no other group's |
| `paced` | `opt[Pace]` | the loop asked of last, none before any is |
| `stage` | `Stage` | how it takes groups |
| `shares` | `std.collections.vector.Vector[Share]` | by instruction, what each store writes once the groups noted last are made |
| `judged` | `std.collections.vector.Vector[Share]` | by instruction, what each store writes by the groups noted since |
| `groups` | `u32` | how many groups were noted |
| `changed` | `bool` | a group was made |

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

