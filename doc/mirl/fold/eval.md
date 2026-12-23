[mirl](../README.md) / [fold](README.md) / **eval**

# mirl.fold.eval

the folder: one operation of the opcode table evaluated on constants

the row decides everything but the arithmetic: its rules type the request
through the one checker, its traps refuse what would trap, its overshift and
order settle shifts past the width and nan comparisons, and its secrecy rule
marks the results. the row's entry in the evaluation table does the rest.

Source: [`src/fold/eval.mach`](../../../src/fold/eval.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md).

| Functions | |
| :--- | :--- |
| [`bits_of`](#bits_of) | the bits of a lane type: an integer's width or a float format's |
| [`fold`](#fold) | evaluate one operation on constants |

---

## Functions

### bits_of

```mach
pub fun bits_of(t: *mirl.ir.type.table.Table, lane: Type) res[u32, Error]
```

the bits of a lane type: an integer's width or a float format's

### fold

```mach
pub fun fold(a: *std.allocator.Allocator, t: *mirl.ir.type.table.Table, nans: Slice[Nans], req: Request) Outcome
```

evaluate one operation on constants

a fold gives exactly what the operation gives when it runs, or refuses: an
operation that would trap is refused by the trap, never answered.

| Parameter | |
| :--- | :--- |
| `a` | the allocator the results are taken from |
| `t` | the type table the request's types are in, which may intern a mask type |
| `nans` | the nan the target's float operations return in each format, at the format's index. a float operation whose result is a nan folds only in a format whose rule is canonical or propagate, and is refused in any other or one past the list |
| `req` | the operation and its constant operands |
| **returns** | the results, owned by the caller until `dnit`, or why there are none |

