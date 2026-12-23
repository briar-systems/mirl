[mirl](../README.md) / [opt](README.md) / **product**

# mirl.opt.product

the two halves of a product taken from one multiply

a product of two registers whose low and high halves are both read is a `mul` and a `mul.high.u` or `mul.high.s` of
the same operands, which are a multiply each. a target whose multiply gives the whole product of two registers in a
pair of them, as x86-64's `mul` and one-operand `imul` do, gives both halves from one, so where such a pair stands in
a block it becomes a `mul.words.u` or `mul.words.s` where the first of the two stood. the low half is the same however
the operands are read, so it pairs with either.

a target states such a multiply as a form that gives the full product at the width of its registers
(`capability.Arithmetic.products`). one that gives it in a register of twice the operands' width is a multiply and a
shift, which selection makes of the parts already.

it runs past the last merging of the neutral rows, so equal operands are one value, and past every row that reads a
product as one.

a product marked kept or volatile is left alone, and so is a pair of which one is marked secret and the other is not.
the pass adds no branch, no memory access and no edge, and its multiply is the one the high half was, so it keeps
constant time.

Source: [`src/opt/product.mach`](../../../src/opt/product.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PRODUCT` | `Pass` | `Pass{...}` | the pass: it replaces instructions within their block, never an edge |

