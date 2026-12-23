[mirl](../README.md) / [machine](README.md) / **verify**

# mirl.machine.verify

the machine form verifier, which a checked compilation runs after every stage

a function holds when every instruction a block places is one of its own,
placed once, and stands against its opcode's row in the function as it is
now: its virtual registers, slots and blocks, and, while its markers state
where its slots' storage lasts, the storage rule (`mirl.machine.lifetime`). a stage
that rewrites an instruction in place is checked here against the same rules
an appended instruction meets. it is linear in the operands, and the storage
rule in the operands, the blocks and the reaches of its marked slots. a
function a step after the sharing of frame slots left is held to the order
of the allocated function (`mirl.machine.order`), linear in its instructions.

Source: [`src/machine/verify.mach`](../../../src/machine/verify.mach)

Uses types from [`mirl.machine.instruction`](instruction.md), [`mirl.machine.order`](order.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unheld`](#unheld) | `rec` | an instruction that does not hold |
| [`Error`](#error) | `tag` | why a function was not verified |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`storage`](#storage) | hold a function of the machine form to the storage rule (`mirl.machine.lifetime`) |
| [`ordered`](#ordered) | hold a function a step after the sharing of frame slots left to the order of the allocated function (`mirl.machine.order`) |
| [`function`](#function) | verify a function of the machine form |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FOREIGN` | `str` | `"instruction the function does not have"` |  |
| `TWICE` | `str` | `"instruction placed in more than one place"` |  |

## Types

### Unheld

```mach
pub rec Unheld {
    block:   Block;
    at:      Instruction;
    refusal: mirl.machine.instruction.Error;
}
```

an instruction that does not hold

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | the block that places it |
| `at` | `Instruction` | the instruction |
| `refusal` | `mirl.machine.instruction.Error` | the fact that does not hold, and the operand it is at |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    fault: Unheld;
}
```

why a function was not verified

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `fault` | `Unheld` | an instruction does not hold |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### storage

```mach
pub fun storage(a: *std.allocator.Allocator, f: *Function) err[Error]
```

hold a function of the machine form to the storage rule (`mirl.machine.lifetime`)

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rule takes |
| `f` | the function, whose markers still state where its slots' storage lasts |
| **returns** | ok, or the first marker or access that does not hold |

### ordered

```mach
pub fun ordered(a: *std.allocator.Allocator, f: *Function, origins: Slice[u32], o: *mirl.machine.order.Order) err[Error]
```

hold a function a step after the sharing of frame slots left to the order of the allocated function
(`mirl.machine.order`)

| Parameter | |
| :--- | :--- |
| `a` | the allocator the rule takes |
| `f` | the function |
| `origins` | each instruction's instruction of the allocated function, NONE for one the frame wrote |
| `o` | the order of the allocated function |
| **returns** | ok, or the first instruction out of the order |

### function

```mach
pub fun function(a: *std.allocator.Allocator, f: *Function, scoped: bool) err[Error]
```

verify a function of the machine form

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk takes |
| `f` | the function |
| `scoped` | its markers still state where its slots' storage lasts, so it is held to the storage rule |
| **returns** | ok, or the first instruction that does not hold |

