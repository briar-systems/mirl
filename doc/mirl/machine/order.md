[mirl](../README.md) / [machine](README.md) / **order**

# mirl.machine.order

the order rule: the steps after the frame slots are shared keep each instruction where it stood

sharing (`mirl.machine.frame.share`) merges slots whose contents are never
live at once by the order of the allocated function, and renames every
operand, extent and marker of a member to its group's first. from there the
members of a group are the same bytes, so no later function states which
member an access was of, and the lowering of copies drops the markers. what
survives is provenance: every step that writes the function anew, the frame,
the lowering of copies, the establishing of states, the expansion of loops
and the cleaning, gives each instruction it writes the origin of the one it
was made from, an instruction of the allocated function the frame took
(`mirl.machine.frame.record.Framed`), and the zeroing, the fusing and the
encoding rewrite or drop instructions in place. so sharing's verdict holds
of the code a step leaves when no access of one member is moved across an
access or marker of another, which holds when no instruction is moved
across another at all.

the rule holds a function to the order of the allocated one (`Order`),
read from each instruction's origin, an instruction the frame wrote, which
has none, read as nothing. along each block the instructions hold origins of
one block of the allocated function, none standing before an instruction it
followed there. a block a loop was split from goes on in the blocks after
the split, so the stretch of the allocated block each block holds may meet
another's only at one instruction, the loop whose steps stand on both
sides. so an instruction moved within its block, into another block, or
across a loop's body is found. what the rule cannot see is an access written
under the origin of an instruction it was not made from.

with i instructions and b blocks, the reading of the order and the rule are
O(i + b log b).

Source: [`src/machine/order.mach`](../../../src/machine/order.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Order`](#order) | `rec` | where each instruction of an allocated function stands, by its id |
| [`Finding`](#finding) | `rec` | an instruction that stands out of the order |

| Functions | |
| :--- | :--- |
| [`empty`](#empty) | an empty order |
| [`dnit`](#dnit) | give back an order's storage |
| [`read`](#read) | read the order of an allocated function into `o`, which held none |
| [`check`](#check) | hold a function a step after sharing left to the order of the allocated function, as the module header says |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ELSEWHERE` | `str` | `"instruction moved into a block the one it was made from was not in"` |  |
| `BEFORE` | `str` | `"instruction moved before one it followed"` |  |
| `ACROSS` | `str` | `"instruction moved across a block split from its own"` |  |

## Types

### Order

```mach
pub rec Order {
    block: std.collections.vector.Vector[u32];
    place: std.collections.vector.Vector[u32];
}
```

where each instruction of an allocated function stands, by its id

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `std.collections.vector.Vector[u32]` | the block that places it, NONE for none |
| `place` | `std.collections.vector.Vector[u32]` | its position in that block |

### Finding

```mach
pub rec Finding {
    block: u32;
    at:    Instruction;
    what:  str;
}
```

an instruction that stands out of the order

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `u32` | the block that places it |
| `at` | `Instruction` | the instruction |
| `what` | `str` | how it stands out of the order |

## Functions

### empty

```mach
pub fun empty(a: *std.allocator.Allocator) Order
```

an empty order

### dnit

```mach
pub fun dnit(o: *Order)
```

give back an order's storage

### read

```mach
pub fun read(f: *Function, o: *Order) res[bool, std.allocator.Error]
```

read the order of an allocated function into `o`, which held none

| Parameter | |
| :--- | :--- |
| `f` | the allocated function, its slots shared |
| `o` | the order, filled |
| **returns** | ok, or the allocator's refusal |

### check

```mach
pub fun check(a: *std.allocator.Allocator, f: *Function, origins: Slice[u32], o: *Order) res[opt[Finding], std.allocator.Error]
```

hold a function a step after sharing left to the order of the allocated function, as the module header says

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rule takes |
| `f` | the function |
| `origins` | each instruction's instruction of the allocated function, NONE for one the frame wrote |
| `o` | the order of the allocated function |
| **returns** | the first instruction out of the order, none when every one holds, or the allocator's refusal |

