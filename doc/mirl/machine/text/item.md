[mirl](../../README.md) / [machine](../README.md) / [text](README.md) / **item**

# mirl.machine.text.item

what a machine form text is made of and printed against

Source: [`src/machine/text/item.mach`](../../../../src/machine/text/item.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Env`](#env) | `rec` | what the names of a text mean, made only by `resolve` from a target |
| [`Item`](#item) | `rec` | one machine function of a text |

| Functions | |
| :--- | :--- |
| [`reserved`](#reserved) | whether a name is one of the grammar's words |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WORDS` | `[22]str` | `[22]str{...}` | every word the grammar gives a meaning where a register, class or instruction's name could stand, which the printer then writes quoted |

## Types

### Env

```mach
pub rec Env {
    set:      *masc.core.set.Set;
    memories: Slice[Memory];
}
```

what the names of a text mean, made only by `resolve` from a target

| Field | Type | |
| :--- | :--- | :--- |
| `set` | `*masc.core.set.Set` | the instruction set of the text's target, whose register file and catalog spell every register and instruction |
| `memories` | `Slice[Memory]` | the memory-backed classes the target supplies, each spelled by the name it states |

### Item

```mach
pub rec Item {
    symbol:   Symbol;
    function: Function;
}
```

one machine function of a text

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `Symbol` | the function of the module it is the code of |
| `function` | `Function` | its machine form |

## Functions

### reserved

```mach
pub fun reserved(name: View) bool
```

whether a name is one of the grammar's words

