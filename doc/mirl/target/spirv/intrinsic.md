[mirl](../../README.md) / [target](../README.md) / [spirv](README.md) / **intrinsic**

# mirl.target.spirv.intrinsic

the code of one target op: the instruction its row states, its result type
made from masc's typing of the row, its arguments held to what that typing
asks of them, and the pointer, truth value or signed texel the program holds
converted to and from what the instruction takes

Source: [`src/target/spirv/intrinsic.mach`](../../../../src/target/spirv/intrinsic.mach)

| Functions | |
| :--- | :--- |
| [`targeted`](#targeted) | a target op: an extended op is OpExtInst of its op's row, its result type and result, the import of its set, made once, and then its own operands; an own op is its row's instruction, its result type and result where the row gives a result, and then its own operands |

---

## Functions

### targeted

```mach
pub fun targeted(e: *Emitter, i: Instruction, d: *InstructionData)
```

a target op: an extended op is OpExtInst of its op's row, its result type
and result, the import of its set, made once, and then its own operands;
an own op is its row's instruction, its result type and result where the
row gives a result, and then its own operands. the own operands are as the
row states them, a variadic one as a list and an optional one left out as
none. the row's requirement is the module's to declare, as every row's is

| Parameter | |
| :--- | :--- |
| `e` | the emitter |
| `i` | the instruction |
| `d` | the instruction's data |

