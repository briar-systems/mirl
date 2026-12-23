[mirl](../README.md) / [build](README.md) / **failure**

# mirl.build.failure

why a builder stopped, and what it was building when it did

Source: [`src/build/failure.mach`](../../../src/build/failure.mach)

Uses types from [`mirl.build.error`](error.md).

| Type | | |
| :--- | :--- | :--- |
| [`Work`](#work) | `tag` | what a builder was building |
| [`Error`](#error) | `rec` | the first failure of a builder |

---

## Types

### Work

```mach
pub tag Work: u8 {
    instruction: Opcode;
    copy:        Instruction;
    result:      Instruction;
    derive:      Instruction;
    block;
    parameter: Block;
    constant;
    global;
    function;
    signature;
    symbol;
    name:  Value;
    label: Block;
    bind:  Binding;
}
```

what a builder was building

| Case | Payload | |
| :--- | :--- | :--- |
| `instruction` | `Opcode` | an instruction of this opcode |
| `copy` | `Instruction` | a copy of this instruction |
| `result` | `Instruction` | a result of this instruction |
| `derive` | `Instruction` | the attributes of this instruction, taken as the sticky ones |
| `block` |  | a block |
| `parameter` | `Block` | a parameter of this block |
| `constant` |  | a constant, or its value in the function |
| `global` |  | a global |
| `function` |  | a function declaration |
| `signature` |  | a function type |
| `symbol` |  | the symbol name of a function or global |
| `name` | `Value` | the name of this value |
| `label` | `Block` | the name of this block |
| `bind` | `Binding` | a value binding record of this variable |

### Error

```mach
pub rec Error {
    error:    mirl.build.error.Error;
    work:     Work;
    function: opt[Function];
}
```

the first failure of a builder

| Field | Type | |
| :--- | :--- | :--- |
| `error` | `mirl.build.error.Error` | why it was refused |
| `work` | `Work` | what was being built |
| `function` | `opt[Function]` | the function it was built in, none outside one |

