[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **operand**

# mirl.target.wasm.operand

how the code of an instruction reads its operands off the operand stack

wasm pops an instruction's operands in the order its signature states, so
each ir operation pushes its operands in an order of its own: a select its
arms before its condition, a call its arguments by the operand each is
placed at and its callee last when it calls indirectly, and every other
operation in operand order. an operation whose code reads an operand more
than once, as an unordered compare tests both operands twice and an
overflow form reads them again for its flag, and an inline assembly block,
which reads its operands into locals its text names, reads every
operand from where it is held, so no operand of it stays on the stack. the
stackifier and the emitter read both facts here, so they agree.

Source: [`src/target/wasm/operand.mach`](../../../../src/target/wasm/operand.mach)

| Functions | |
| :--- | :--- |
| [`direct`](#direct) | the function a callee names when it is the address of one, at no offset |
| [`at`](#at) | the operand a place names, 0 for any other place |
| [`places`](#places) | the places of a placed call or return |
| [`dense`](#dense) | whether a switch is dense enough for one table of its targets: a selector of at most 32 bits whose cases span few values per case |
| [`checked`](#checked) | whether an operation is an overflow form, its result and whether it overflowed |
| [`rereads`](#rereads) | whether the code of an instruction reads an operand more than once, or pushes its operands itself |
| [`leading`](#leading) | whether a shuffle gives the first lanes of its first operand in their order, which that operand's own v128 is, as nothing reads a v128 past the lanes of its type |
| [`order`](#order) | the operands of an instruction in the order its code pushes them, a splat its one value once and a shuffle that is its first operand (`leading`) that one alone |
| [`result_order`](#result_order) | the results of a placed call in the order its code leaves them, by the operand each is placed at, the rest in result order |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DENSE` | `u64` | `4` | the most a switch's table spans per case before it is a chain of tests |

## Functions

### direct

```mach
pub fun direct(m: *Module, b: *Body, callee: Value) opt[Function]
```

the function a callee names when it is the address of one, at no offset

### at

```mach
pub fun at(p: Placed) u32
```

the operand a place names, 0 for any other place

### places

```mach
pub fun places(d: *InstructionData) *Placed
```

the places of a placed call or return

### dense

```mach
pub fun dense(d: *InstructionData, width: u32) bool
```

whether a switch is dense enough for one table of its targets: a selector
of at most 32 bits whose cases span few values per case

### checked

```mach
pub fun checked(op: Opcode) bool
```

whether an operation is an overflow form, its result and whether it overflowed

### rereads

```mach
pub fun rereads(d: *InstructionData, width: u32, column: opt[u32]) bool
```

whether the code of an instruction reads an operand more than once, or
pushes its operands itself

| Parameter | |
| :--- | :--- |
| `width` | the width of its first operand, as a switch's selector |
| `column` | the lane column of its first operand, none where that is no vector |

### leading

```mach
pub fun leading(m: *Module, b: *Body, d: *InstructionData) bool
```

whether a shuffle gives the first lanes of its first operand in their order, which that operand's own v128 is, as
nothing reads a v128 past the lanes of its type

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body |
| `d` | the instruction |
| **returns** | whether it is such a shuffle |

### order

```mach
pub fun order(m: *Module, b: *Body, d: *InstructionData, out: *std.collections.vector.Vector[usize]) res[bool, std.allocator.Error]
```

the operands of an instruction in the order its code pushes them, a splat its one value once and a shuffle that is
its first operand (`leading`) that one alone

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body |
| `d` | the instruction |
| `out` | the operand positions, in push order |
| **returns** | true, false where the places of a placed call or return order no operands, or the allocator's refusal |

### result_order

```mach
pub fun result_order(d: *InstructionData, out: *std.collections.vector.Vector[usize]) res[bool, std.allocator.Error]
```

the results of a placed call in the order its code leaves them, by the
operand each is placed at, the rest in result order

