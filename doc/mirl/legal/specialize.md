[mirl](../README.md) / [legal](README.md) / **specialize**

# mirl.legal.specialize

specialization constants made their defaults where no consumer sets them

a target that declares its specialization `fold` runs code no consumer
specializes, so each specialization constant of the module is the default
it states. the pass makes every one the integer or float constant of its
default in its own place in the module's table, so every use of it, an
operand, an edge's argument, an aggregate's element or an initial value,
reads the default, and it runs ahead of every other pass so each of them
reads a number. a target that declares `none` holds no specialization
constant, so the first one is refused, named, before anything changes. the
decision reads the target's statement alone, never a name. the pass changes
no code, so it keeps constant time.

Source: [`src/legal/specialize.mach`](../../../src/legal/specialize.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SPECIALIZE` | `Pass` | `Pass{...}` | the pass: it gives each specialization constant its default and never touches an instruction, an edge or a block |

