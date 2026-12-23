[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **storage**

# mirl.ir.cfg.storage

where the storage of each slot a marker names is begun, the one forward dataflow every reader of `slot.begin` and
`slot.end` takes: the storage rule of the verifier and the inliner's copy of a body

at each point a slot is begun on some path from the entry (may) and on every path (must). a begin makes it begun
on both, an end on neither, and where paths join may is the union of what reaches and must the intersection, over
the blocks the entry reaches in reverse postorder to a fixed point. nothing is begun at the entry. each alloca a
marker names takes a number, a bit of every set, and a slot no marker names takes none: it lasts the whole function
and is not tracked. a block the entry does not reach is not walked.

cost: one scan of the body, and passes over the reached blocks until nothing changes, each of the instructions of
those blocks and the words of a set per edge, a word per 64 slots marked.

Source: [`src/ir/cfg/storage.mach`](../../../../src/ir/cfg/storage.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Storage`](#storage) | `rec` | the state of every marked slot of one body |
| [`Stray`](#stray) | `rec` | a marker whose operand is no alloca's result |

| Functions | |
| :--- | :--- |
| [`init`](#init) | no state, taking storage from `a` |
| [`dnit`](#dnit) | give back the storage of a state |
| [`alloca_of`](#alloca_of) | the alloca a marker's operand is the result of |
| [`numbered`](#numbered) | number the slots the markers of body `b` name, every block's, reached or not |
| [`enter`](#enter) | set the walk's point to the start of block `k`: what is begun out of each predecessor the entry reaches and the solution has seen, nothing at the entry |
| [`step`](#step) | move the walk's point past instruction `d` of body `b`: a begin of a numbered slot begins it on every path, an end ends it on every path, and any other instruction changes nothing |
| [`solve`](#solve) | solve what is begun out of every block the entry reaches, the slots numbered first |
| [`may`](#may) | whether the slot of alloca `x` is begun on some path to the walk's point, false for a slot no marker names |
| [`must`](#must) | whether the slot of alloca `x` is begun on every path to the walk's point, false for a slot no marker names |
| [`marked`](#marked) | whether the slot of alloca `x` is named by a marker of the body |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no slot: an instruction that is no alloca a marker names |

## Types

### Storage

```mach
pub rec Storage {
    number: std.collections.vector.Vector[u32];
    slots:  u32;
    words:  usize;
    may:    std.collections.vector.Vector[u64];
    must:   std.collections.vector.Vector[u64];
    seen:   std.collections.vector.Vector[bool];
    cur:    std.collections.vector.Vector[u64];
    all:    std.collections.vector.Vector[u64];
}
```

the state of every marked slot of one body

| Field | Type | |
| :--- | :--- | :--- |
| `number` | `std.collections.vector.Vector[u32]` | each instruction's slot number where it is an alloca a marker names, NONE for any other |
| `slots` | `u32` | how many slots a marker names |
| `words` | `usize` | the words of one set, a bit per slot |
| `may` | `std.collections.vector.Vector[u64]` | each block's slots begun out of it on some path |
| `must` | `std.collections.vector.Vector[u64]` | each block's slots begun out of it on every path |
| `seen` | `std.collections.vector.Vector[bool]` | each block, whether its sets out were computed |
| `cur` | `std.collections.vector.Vector[u64]` | the slots begun on some path at the walk's point |
| `all` | `std.collections.vector.Vector[u64]` | the slots begun on every path at the walk's point |

### Stray

```mach
pub rec Stray {
    block: Block;
    at:    Instruction;
}
```

a marker whose operand is no alloca's result

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | the block it stands in |
| `at` | `Instruction` | the marker |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Storage
```

no state, taking storage from `a`

### dnit

```mach
pub fun dnit(s: *Storage)
```

give back the storage of a state

### alloca_of

```mach
pub fun alloca_of(b: *Body, d: *InstructionData) u32
```

the alloca a marker's operand is the result of

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `d` | the marker |
| **returns** | the alloca, NONE where the operand is no alloca's result |

### numbered

```mach
pub fun numbered(s: *Storage, b: *Body) res[opt[Stray], std.allocator.Error]
```

number the slots the markers of body `b` name, every block's, reached or not

| Parameter | |
| :--- | :--- |
| `s` | the state, which forgets any body it held |
| `b` | the body |
| **returns** | none, or the first marker whose operand is no alloca's result, after which the numbering is partial, or the allocator's refusal |

### enter

```mach
pub fun enter(s: *Storage, g: *Graph, d: *Dominance, k: u32)
```

set the walk's point to the start of block `k`: what is begun out of each predecessor the entry reaches and the
solution has seen, nothing at the entry. a body with no slot marked has no state to set

| Parameter | |
| :--- | :--- |
| `s` | the state |
| `g` | the body's graph view |
| `d` | its dominance |
| `k` | the block |

### step

```mach
pub fun step(s: *Storage, b: *Body, d: *InstructionData)
```

move the walk's point past instruction `d` of body `b`: a begin of a numbered slot begins it on every path, an end
ends it on every path, and any other instruction changes nothing

### solve

```mach
pub fun solve(s: *Storage, b: *Body, g: *Graph, d: *Dominance) err[std.allocator.Error]
```

solve what is begun out of every block the entry reaches, the slots numbered first

| Parameter | |
| :--- | :--- |
| `s` | the state, numbered over `b` |
| `b` | the body |
| `g` | its graph view |
| `d` | its dominance |
| **returns** | nothing, or the allocator's refusal |

### may

```mach
pub fun may(s: *Storage, x: Instruction) bool
```

whether the slot of alloca `x` is begun on some path to the walk's point, false for a slot no marker names

### must

```mach
pub fun must(s: *Storage, x: Instruction) bool
```

whether the slot of alloca `x` is begun on every path to the walk's point, false for a slot no marker names

### marked

```mach
pub fun marked(s: *Storage, x: Instruction) bool
```

whether the slot of alloca `x` is named by a marker of the body

