[mirl](../../README.md) / [legal](../README.md) / [abi](README.md) / **outgoing**

# mirl.legal.abi.outgoing

the pieces of a value that travels out, an argument at its call or a result
at its return, formed from the value, from the memory it was loaded from or
from a slot it is stored to

Source: [`src/legal/abi/outgoing.mach`](../../../../src/legal/abi/outgoing.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Sent`](#sent) | `rec` | a value about to travel and what it travels from |

| Functions | |
| :--- | :--- |
| [`copy_align`](#copy_align) | the alignment a copy from a load may assume at both addresses |
| [`copy_flags`](#copy_flags) | what the reads of the copy of value `x` from the memory load `from` read state: public where the load states its access public and the value holds no secret, and coherent where the load is |
| [`copied_from`](#copied_from) | the load a value that travels by reference is copied from, at the load: an aggregate's, when it is in the block of the instruction the value travels at and so runs once for each time that instruction does |
| [`sent`](#sent-1) | a value that travels out, with its type, its shape and its secrecy |
| [`send`](#send) | the pieces of one value that travels out, at the end of out, with their places |

---

## Types

### Sent

```mach
pub rec Sent {
    value:  Value;
    ty:     Type;
    shape:  mirl.ir.type.table.Shape;
    secret: bool;
}
```

a value about to travel and what it travels from

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the value |
| `ty` | `Type` | its type |
| `shape` | `mirl.ir.type.table.Shape` | its shape |
| `secret` | `bool` | whether it is secret |

## Functions

### copy_align

```mach
pub fun copy_align(w: *Work, from: Instruction, to: u64) u64
```

the alignment a copy from a load may assume at both addresses

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `from` | the load the copy stands for |
| `to` | the destination's alignment in bytes |
| **returns** | the lesser of the load's stated alignment and the destination's |

### copy_flags

```mach
pub fun copy_flags(w: *Work, x: Sent, from: Instruction) Flags
```

what the reads of the copy of value `x` from the memory load `from` read state: public where the load states its
access public and the value holds no secret, and coherent where the load is

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `x` | the value |
| `from` | the load it was read by |
| **returns** | the flags |

### copied_from

```mach
pub fun copied_from(w: *Work, x: Sent, at: Instruction) opt[Instruction]
```

the load a value that travels by reference is copied from, at the load: an
aggregate's, when it is in the block of the instruction the value travels
at and so runs once for each time that instruction does. none when the value
is stored whole just ahead of that instruction

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `x` | the value |
| `at` | the instruction it travels at |
| **returns** | the load, or none |

### sent

```mach
pub fun sent(w: *Work, v: Value) res[Sent, mirl.pass.refusal.Error]
```

a value that travels out, with its type, its shape and its secrecy

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `v` | the value |
| **returns** | it with what it travels from |

### send

```mach
pub fun send(w: *Work, bld: *Builder, at: Instruction, side: Side, x: Sent, passed: Passed, asg: *Assignment, out: *Vector[Value], places: *Vector[Placed], direct: bool, held: opt[Secrecy], ending: *Vector[Value]) err[mirl.pass.refusal.Error]
```

the pieces of one value that travels out, at the end of out, with their
places

| Parameter | |
| :--- | :--- |
| `w` | the lowering |
| `bld` | the builder, ahead of the instruction the value travels at |
| `at` | that instruction |
| `side` | which value it is, for a refusal |
| `x` | the value |
| `passed` | how it travels |
| `asg` | the assignment |
| `out` | the piece values |
| `places` | where each travels |
| `direct` | whether it travels with no memory between, as `Direct` states |
| `held` | what a declaration states of its secrecy, which a slot it is laid in states where the value is not secret (`slot`), none for none |
| `ending` | the slots made for an argument that the call reads through their address, begun here, whose storage ends just past the call |

