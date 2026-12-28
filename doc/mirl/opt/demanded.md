[mirl](../README.md) / [opt](README.md) / **demanded**

# mirl.opt.demanded

demanded bits: an operation that changes no bit any reader of its result reads becomes its operand

each integer value of at most 64 bits is given the bits its readers demand, a mask grown from nothing until no
mask grows, each reader demanding of its operands what its own result's demand takes of them
(`mirl.transform.demand`), and an edge's argument what its parameter demands. then `and(x, k)` whose demanded bits
lie within k, and `or(x, k)` or `xor(x, k)` whose demanded bits miss k, read as x wherever the result is read, and the
result is replaced by x. so does the end of a run of extensions and truncations each of which keeps every demanded
bit, where the run started from: a value of the result's type takes its place, and a wider one truncated to the type
takes an extension's. a variable bound to the result keeps what it held, through the operation stated as a step over
its operand, where a step states it (`mirl.ir.body.salvage_bound`), and becomes unavailable where none does.

the rule by which an operation is left alone: its type is no scalar integer of at most 64 bits, neither operand is
a constant, a demanded bit is one the operation changes, or the operation is kept or volatile. a value no reader
demands anything of is left to dead code removal. a secret is narrowed as any other value: the pass skips every
function that requires constant time, the only one a secrecy mark binds in (`mirl.ir.module.secret_in`).

it costs the function's operands times the rounds until no mask grows, at most a value's bits each. it reads nothing
an analysis gives. it takes the place of operations, so it is held to no constant-time proof and breaks constant
time: every function that requires it is skipped.

Source: [`src/opt/demanded.mach`](../../../src/opt/demanded.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `DEMANDED` | `Pass` | `Pass{...}` | the pass: it replaces results in place and changes no edge |

