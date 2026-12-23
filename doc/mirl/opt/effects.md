[mirl](../README.md) / [opt](README.md) / **effects**

# mirl.opt.effects

infer call effects from bodies and their direct call graph

Source: [`src/opt/effects.mach`](../../../src/opt/effects.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Impurity`](#impurity) | `rec` | an instruction of a pure function's body that reaches memory outside its frame |

| Functions | |
| :--- | :--- |
| [`impure`](#impure) | the first instruction of the body of each function of the unit that states it is pure (`function.pure`) whose effects, as the one inference finds them, reach memory outside its frame: an access of a place that is not its own private slot, or a call whose callee's joined effects read or write |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EFFECTS` | `Pass` | `Pass{...}` | publish summaries and refresh caller origin analysis when inputs change |

## Types

### Impurity

```mach
pub rec Impurity {
    at:     Instruction;
    writes: bool;
}
```

an instruction of a pure function's body that reaches memory outside its frame

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Instruction` | the instruction, an access or a call |
| `writes` | `bool` | it writes there, else it reads |

## Functions

### impure

```mach
pub fun impure[T](c: *Context, on: fun(*T, Function, Impurity) err[mirl.pass.refusal.Error], ctx: *T) err[mirl.pass.refusal.Error]
```

the first instruction of the body of each function of the unit that states it is pure (`function.pure`) whose
effects, as the one inference finds them, reach memory outside its frame: an access of a place that is not its own
private slot, or a call whose callee's joined effects read or write. a write is preferred to a read. `on` is called
with each such function and its instruction, and every pure function whose body reaches none is left alone

| Parameter | |
| :--- | :--- |
| `c` | the unit |
| `on` | told of each function that breaks its statement |
| `ctx` | what `on` reads |
| **returns** | nothing, or why the inference was refused |

