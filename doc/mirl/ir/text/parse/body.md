[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **body**

# mirl.ir.text.parse.body

reading a function body

a body is read in three steps. the first makes every block, with its
parameters, and binds every name an instruction gives, so a branch can name
a block written after it and a use can name a value defined after it. the
second builds each instruction through the builder once every value it uses
is built, since the builder types an instruction from its operands and a
literal is typed from the values around it. a block's instructions go to
the position their statement stands at whatever order they are built in.
the third refuses what is left: a value nothing defines, or one that is
only defined by an instruction that needs it. value binding records are
bound last, once every value they read is built, each at the position its
statement stands at among its block's instructions.

Source: [`src/ir/text/parse/body.mach`](../../../../../src/ir/text/parse/body.mach)

Uses types from [`mirl.ir.text.parse.item`](item.md).

| Functions | |
| :--- | :--- |
| [`places`](#places) | read a bracketed list of places into `out` |
| [`function`](#function) | read the body of a function, from its `{`, its entry's parameters from the function's parameter list, and the places of its entry's parameters from their list when the function is placed |

---

## Functions

### places

```mach
pub fun places(p: *Parser, out: *std.collections.vector.Vector[Placed])
```

read a bracketed list of places into `out`

### function

```mach
pub fun function(p: *Parser, at: mirl.ir.text.parse.item.Body)
```

read the body of a function, from its `{`, its entry's parameters from the
function's parameter list, and the places of its entry's parameters from
their list when the function is placed

