[mirl](../README.md) / [ir](README.md) / **together**

# mirl.ir.together

which blocks hold an instruction the invocations of a shader run together

a barrier waits for the other invocations, and a group operation, a derivative and a multiply of cooperative
matrices read them, so one may not come to stand where fewer of them run it: in a copy for one way of a branch, in a
copy of a loop's body picked by the trips left, or in a loop they leave after different numbers of rounds.

Source: [`src/ir/together.mach`](../../../src/ir/together.mach)

Uses types from [`mirl.ir.type.table`](type/table.md).

| Functions | |
| :--- | :--- |
| [`held`](#held) | whether a block of a function for a target that holds such instructions holds one: a target op that is no value, or a call, whose callee may hold one |
| [`mark`](#mark) | mark each block of a function for a target that holds such instructions by whether it holds one |

---

## Functions

### held

```mach
pub fun held(b: *Body, t: *mirl.ir.type.table.Table, x: Block) bool
```

whether a block of a function for a target that holds such instructions holds one: a target op that is no value, or a
call, whose callee may hold one. one that makes a handle counts too, as no join may meet two (`type_table.handled`)

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `t` | the module's types |
| `x` | the block |
| **returns** | whether it holds one |

### mark

```mach
pub fun mark(b: *Body, t: *mirl.ir.type.table.Table, out: *std.collections.vector.Vector[bool]) err[std.allocator.Error]
```

mark each block of a function for a target that holds such instructions by whether it holds one

| Parameter | |
| :--- | :--- |
| `b` | the function's body |
| `t` | the module's types |
| `out` | an empty list, filled with a mark per block |
| **returns** | the allocator's refusal |

