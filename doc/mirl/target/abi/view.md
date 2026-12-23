[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **view**

# mirl.target.abi.view

the type view: an ir type as a calling convention reads it

a convention derives its own aggregate facts, such as eightbyte classes,
homogeneous aggregates or flattened leaves, by walking a view. every size,
alignment and offset in a view was asked of the target's data layout when
the view was described, so no convention computes one. an array keeps one
child for its element however long it is, and the stride its elements are at.

Source: [`src/target/abi/view.mach`](../../../../src/target/abi/view.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Real`](#real) | `rec` | a float and the width its number format row states |
| [`Elements`](#elements) | `rec` | an array's elements |
| [`Shape`](#shape) | `tag` | what a node is |
| [`Room`](#room) | `tag` | how much memory a node takes |
| [`Node`](#node) | `rec` | one node of a view |
| [`View`](#view) | `rec` | the nodes of every type described into it, one call's alone or every type described over a layout (`mirl.target.abi.call.Described`) |

| Functions | |
| :--- | :--- |
| [`node`](#node-1) | the node at an index |
| [`child`](#child) | the index of child `k` of the node at `at`, which has more than k children |
| [`aggregate`](#aggregate) | whether a node is an aggregate: a structure, an array or a union |

---

## Types

### Real

```mach
pub rec Real {
    format: Format;
    width:  u32;
}
```

a float and the width its number format row states

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `Format` | the row of the number format table |
| `width` | `u32` | the row's width in bits |

### Elements

```mach
pub rec Elements {
    count:  u64;
    stride: u64;
}
```

an array's elements

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u64` | how many there are |
| `stride` | `u64` | the bytes from one to the next |

### Shape

```mach
pub tag Shape: u8 {
    integer: u32;
    pointer: u32;
    float:   Real;
    vector:  u32;
    array:   Elements;
    structure;
    union;
    handle;
}
```

what a node is

| Case | Payload | |
| :--- | :--- | :--- |
| `integer` | `u32` | a signless integer of this many bits |
| `pointer` | `u32` | a pointer into this address space |
| `float` | `Real` | a float in a number format |
| `vector` | `u32` | this many lanes, its one child being the lane |
| `array` | `Elements` | its elements, its one child being the element |
| `structure` |  | its children are the members, at their offsets |
| `union` |  | its children are the members, each at offset 0 |
| `handle` |  | an opaque value the target declares |

### Room

```mach
pub tag Room: u8 {
    unsized;
    laid: Extent;
}
```

how much memory a node takes

| Case | Payload | |
| :--- | :--- | :--- |
| `unsized` |  | none, as a handle or a pointer into a logical space has |
| `laid` | `Extent` | its size and alignment |

### Node

```mach
pub rec Node {
    ty:      Type;
    shape:   Shape;
    room:    Room;
    offset:  u64;
    first:   u32;
    count:   u32;
    natural: u64;
}
```

one node of a view

| Field | Type | |
| :--- | :--- | :--- |
| `ty` | `Type` | the ir type it describes |
| `shape` | `Shape` | what it is |
| `room` | `Room` | how much memory it takes |
| `offset` | `u64` | its byte offset in its parent, 0 for a root, an element, a lane or a union member |
| `first` | `u32` | the index of its first child, a node's children stored together |
| `count` | `u32` | how many children it has |
| `natural` | `u64` | the alignment its members give it, before any it states for itself (`mirl.target.layout.natural`), 0 for one with no room |

### View

```mach
pub rec View {
    nodes: Vector[Node];
}
```

the nodes of every type described into it, one call's alone or every type
described over a layout (`mirl.target.abi.call.Described`)

## Functions

### node

```mach
pub fun node(v: *View, at: u32) *Node
```

the node at an index

### child

```mach
pub fun child(v: *View, at: u32, k: u32) u32
```

the index of child `k` of the node at `at`, which has more than k children

### aggregate

```mach
pub fun aggregate(n: *Node) bool
```

whether a node is an aggregate: a structure, an array or a union

