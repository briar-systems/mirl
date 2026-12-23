[mirl](../README.md) / [ir](README.md) / **native**

# mirl.ir.native

target op items: one instruction of an instruction set the target's catalog names

an item names an instruction set of its target's catalog and one op in it, as
masc's rows of that set state them, and the types of the results the op
gives. the operands are the instruction's own, in the order the op's row
states its operands after the ones the target supplies, so the item states
no type of theirs. the item states whether it reads and writes memory, which
must be at least what the op's row asks of it
(`mirl.target.capability.row_declaration`), so a pass reads the item by its
declared effects alone and never needs the target's catalog. which sets a target
holds is its declaration (`mirl.target.capability.Ops`), never the item's.

Source: [`src/ir/native.mach`](../../../src/ir/native.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Op`](#op) | `rec` | one target op |

| Functions | |
| :--- | :--- |
| [`touches`](#touches) | whether an op touches memory, the one fact its opcode is chosen by |
| [`copy`](#copy) | an op copied into storage of its own, itself, its names and its result types |
| [`dnit`](#dnit) | give back what `copy` made, the op itself with it |

---

## Types

### Op

```mach
pub rec Op {
    set:     View;
    name:    View;
    results: Slice[Type];
    reads:   bool;
    writes:  bool;
}
```

one target op

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `View` | the instruction set, as the target's catalog names it |
| `name` | `View` | the op within the set, as the set names it |
| `results` | `Slice[Type]` | the types of its results, in order |
| `reads` | `bool` | it reads memory |
| `writes` | `bool` | it writes memory |

## Functions

### touches

```mach
pub fun touches(o: *Op) bool
```

whether an op touches memory, the one fact its opcode is chosen by

### copy

```mach
pub fun copy(a: *std.allocator.Allocator, o: *Op) res[*Op, std.allocator.Error]
```

an op copied into storage of its own, itself, its names and its result types

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, o: *Op) err[std.allocator.Error]
```

give back what `copy` made, the op itself with it

