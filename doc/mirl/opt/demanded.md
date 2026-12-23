[mirl](../README.md) / [opt](README.md) / **demanded**

# mirl.opt.demanded

demanded bits: an `and`, `or` or `xor` with a constant that changes no bit any reader of its result reads becomes
its other operand

each integer value of at most 64 bits is given the bits its readers demand, a mask grown from nothing until no
mask grows: `trunc` and `ext.u` demand of their operand the bits of the narrower type the result demands, `and`
with a constant demands the result's bits within the constant, `or` with a constant those outside it, `xor` the
result's bits, a left shift by a constant the result's bits shifted right and a logical right shift by a constant
those shifted left (the count all of its bits), `add`, `sub` and `mul` every bit up to the highest the result
demands, since a carry only moves up, and an edge's argument what its parameter demands. every other reader
demands every bit of every operand, so a store, a call, a compare, a branch, a return and an operation the pass
does not model each read the whole value. then `and(x, k)` whose demanded bits lie within k, and `or(x, k)` or
`xor(x, k)` whose demanded bits miss k, read as x wherever the result is read, and the result is replaced by x.

the rule by which an operation is left alone: its type is no scalar integer of at most 64 bits, neither operand is
a constant, a demanded bit is one the constant changes, or the operation is kept or volatile. a value no reader
demands anything of is left to dead code removal. a secret is narrowed as any other value: the pass skips every
function that requires constant time, the only one a secrecy mark binds in (`mirl.ir.module.secret_in`).

it costs the function's operands times the rounds until no mask grows, at most a value's bits each. it reads
nothing an analysis gives. it removes operations, so it is held to no constant-time proof and breaks constant
time: every function that requires it is skipped.

Source: [`src/opt/demanded.mach`](../../../src/opt/demanded.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEMANDED` | `Pass` | `Pass{...}` | the pass: it replaces results in place and changes no edge |

