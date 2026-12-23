[mirl](../README.md) / [ir](README.md) / **assembly**

# mirl.ir.assembly

inline assembly items: an opaque block of target assembly and what it binds

a block is text masc reads in the target's set, never mirl. each of its
operands is named in the text as `{name}`, states what it may be placed in
as masc's constraint states it and how the block uses it, and binds one
value of the type it states. an operand the block reads binds an operand of
the instruction, the fixed and tail operands in the order the block states
them, and so does every memory and immediate operand: a memory operand's
value is the address the block reaches memory through and an immediate's a
constant. an operand of a register class the block writes binds a result,
the results in the order the block states them, so a register the block
reads and writes binds both, of one type. an operand placed by its value
binds as a register does, and selection places it: as an immediate where
the value is a constant the instruction takes there, in a register of the
class it holds the type in where the instruction takes one at every name,
and otherwise in memory it puts the value in for the block and reads it
back from. the block states what it reads
and writes of memory beyond its memory operands, which masc's footprint of
it must not exceed, so a pass reads the item by its declared effects alone.
a block may state a selection, a spelling of the set's own that mirl hands
masc unchanged, whose extensions it may use past its function's
(`mirl.target.head`).

Source: [`src/ir/assembly.mach`](../../../src/ir/assembly.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Operand`](#operand) | `rec` | an operand of a block |
| [`Placement`](#placement) | `tag` | what an operand of a block may be placed in |
| [`Points`](#points) | `tag` | what the type of a pointer an operand's memory holds states of the storage the pointer reaches |
| [`Assembly`](#assembly) | `rec` | one block |

| Functions | |
| :--- | :--- |
| [`memory`](#memory) | whether an operand is stated to be memory |
| [`takes`](#takes) | whether operand `o` binds an operand of the instruction: one the block reads, and every memory and immediate operand |
| [`gives`](#gives) | whether operand `o` binds a result of the instruction: a register the block writes, or one placed by its value |
| [`taken`](#taken) | how many operands of the instruction a block binds |
| [`binding`](#binding) | the operand of a block that binds the instruction's operand `n`, or its result `n` where `result`, none where no operand of the block does |
| [`copy`](#copy) | a block copied into storage of its own, itself, its text, operand list and names |
| [`dnit`](#dnit) | give back what `copy` made, the block itself with it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST_OPERANDS` | `u32` | `30` | the most operands one block binds, which bounds the places one item's memory effect holds and so the pairs `memory.conflicts` compares |

## Types

### Operand

```mach
pub rec Operand {
    name:      View;
    role:      masc.core.operand.Role;
    placement: Placement;
    ty:        Type;
    points:    Points;
}
```

an operand of a block

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | how the text names it, without its braces |
| `role` | `masc.core.operand.Role` | how the block uses it, as masc's operand roles state: a register read, written or both, the memory an address reaches read, written or both, and an immediate read |
| `placement` | `Placement` | what it may be placed in |
| `ty` | `Type` | the type of the value it binds |
| `points` | `Points` | of memory holding a pointer, what the pointer's type states of the storage it reaches, which a load of the pointer from it leaves the address the block reaches that storage by |

### Placement

```mach
pub tag Placement: u8 {
    stated: masc.inline.Constraint;
    value;
}
```

what an operand of a block may be placed in

| Case | Payload | |
| :--- | :--- | :--- |
| `stated` | `masc.inline.Constraint` | what masc's constraint states, never a chosen one |
| `value` |  | what selection chooses by the value it binds: an immediate, a register of its class or memory |

### Points

```mach
pub tag Points: u8 {
    unstated;
    public;
    secret;
}
```

what the type of a pointer an operand's memory holds states of the storage the pointer reaches

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | nothing, as of memory holding no pointer, or a pointer to storage holding a secret in some bytes and not in others |
| `public` |  | it holds no secret |
| `secret` |  | every byte of it holds a secret |

### Assembly

```mach
pub rec Assembly {
    text:      View;
    operands:  Slice[Operand];
    reads:     bool;
    writes:    bool;
    selection: View;
}
```

one block

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `View` | its text in the set's source dialect |
| `operands` | `Slice[Operand]` | its operands, in the order the text's names and the instruction's values follow |
| `reads` | `bool` | it reads memory beyond its memory operands |
| `writes` | `bool` | it writes memory beyond its memory operands |
| `selection` | `View` | the selection it states in masc's spelling of the set's, as `x86-64,avx2`, empty for none, which reads it under its function's context alone |

## Functions

### memory

```mach
pub fun memory(o: *Operand) bool
```

whether an operand is stated to be memory

### takes

```mach
pub fun takes(o: *Operand) bool
```

whether operand `o` binds an operand of the instruction: one the block
reads, and every memory and immediate operand

### gives

```mach
pub fun gives(o: *Operand) bool
```

whether operand `o` binds a result of the instruction: a register the block writes, or one placed by its value

### taken

```mach
pub fun taken(b: *Assembly) u32
```

how many operands of the instruction a block binds

### binding

```mach
pub fun binding(b: *Assembly, n: usize, result: bool) opt[*Operand]
```

the operand of a block that binds the instruction's operand `n`, or its result `n` where `result`, none where no
operand of the block does

### copy

```mach
pub fun copy(a: *std.allocator.Allocator, b: *Assembly) res[*Assembly, std.allocator.Error]
```

a block copied into storage of its own, itself, its text, operand list and names

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, b: *Assembly) err[std.allocator.Error]
```

give back what `copy` made, the block itself with it

