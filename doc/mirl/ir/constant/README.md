[mirl](../../README.md) / [ir](../README.md) / **constant**

# mirl.ir.constant

constants: the values a module states without running it

a constant is typed and owned by its module. an aggregate holds other
constants, so an initial value can hold the addresses of globals and
functions at any depth. a specialization constant states its default, and
its value is the one its consumer sets. what two constants or a constant's
elements at any depth amount to is asked of `mirl.ir.constant.classify`.

The directory's root module is [`mirl.ir.constant`](../constant.md).

| Module | |
| :--- | :--- |
| [`classify`](classify.md) | whether constants of a module are equal, zero, or the consumer's to set |

