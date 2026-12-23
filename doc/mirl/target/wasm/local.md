[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **local**

# mirl.target.wasm.local

where each value of a function is held: on the operand stack, or in a local

a value stays on the stack when the instruction after its definition reads
it, as its one use and an operand the instruction pushes, never an argument
of its edges, which each edge pushes again on its own path, so the code is
the ir's own order and nothing moves: walking an instruction's operands
back from the last it pushes, each one the instruction just before defines
is taken into it, and that instruction's operands after it. every other
value with a use is held in a local of its value type. a local is assigned
by live range: the function's blocks are numbered in the order their code
is laid out, a value's range spans every point it is defined, read or live
at, by the ir's liveness, and values of one type whose ranges do not meet
share a local. a block parameter is written by the edges into it, so its
range spans those edges too. a function's params are its first locals, by
the operand each entry piece is placed at.

the interior of a named form an instruction computes whole, as an
atomic.sub's neg or a half extension's shuffle, is consumed: it is emitted
nowhere, holds no local and takes nothing onto the stack, wherever in its
block it stands, and the root pushes the form's leaves in its place, so
each leaf's range spans the root as well as its own readers. a leaf the
instruction just before the root defines stays on the stack as any operand
does, the consumed instructions between them emitting nothing.

Source: [`src/target/wasm/local.mach`](../../../../src/target/wasm/local.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Locals`](#locals) | `rec` | where a function's values are held |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back what a function's locals hold |
| [`add`](#add) | a new local of a value type, after every other |
| [`assign`](#assign) | where a function's values are held |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xFFFF_FFFF` | no local |

## Types

### Locals

```mach
pub rec Locals {
    home:     std.collections.vector.Vector[u32];
    stacked:  std.collections.vector.Vector[bool];
    consumed: std.collections.vector.Vector[bool];
    params:   u32;
    types:    std.collections.vector.Vector[u32];
}
```

where a function's values are held

| Field | Type | |
| :--- | :--- | :--- |
| `home` | `std.collections.vector.Vector[u32]` | per value, its local, NONE for a value on the stack, a constant or one nothing reads |
| `stacked` | `std.collections.vector.Vector[bool]` | per value, whether it stays on the stack |
| `consumed` | `std.collections.vector.Vector[bool]` | per value, whether it is the interior of a form its root computes whole, which nothing emits |
| `params` | `u32` | how many params the function has, its first locals |
| `types` | `std.collections.vector.Vector[u32]` | the value type of each local after the params, in index order |

## Functions

### dnit

```mach
pub fun dnit(l: *Locals)
```

give back what a function's locals hold

### add

```mach
pub fun add(l: *Locals, code: u32) res[u32, std.allocator.Error]
```

a new local of a value type, after every other

### assign

```mach
pub fun assign(a: *std.allocator.Allocator, m: *Module, b: *Body, order: *std.collections.vector.Vector[u32], live: *Liveness, params: *std.collections.vector.Vector[u32], pointer: u32) res[Locals, Error]
```

where a function's values are held

| Parameter | |
| :--- | :--- |
| `a` | the allocator the locals take |
| `m` | the module |
| `b` | the function's body |
| `order` | its blocks in the order their code is laid out |
| `live` | its liveness |
| `params` | the value type of each of the function's params |
| `pointer` | the value type of an address |
| **returns** | the locals, given back with `dnit`, or why there are none |

