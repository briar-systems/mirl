[mirl](../README.md) / [ir](README.md) / **id**

# mirl.ir.id

the ids that name the entities of a module and the bodies of its functions

a function, global or constant id indexes its module, and a block, value or
instruction id indexes the body of the function that made it.

Source: [`src/ir/id.mach`](../../../src/ir/id.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Function`](#function) | `def` | a function, as an id into its module |
| [`Global`](#global) | `def` | a global, as an id into its module |
| [`Constant`](#constant) | `def` | a constant, as an id into its module |
| [`Block`](#block) | `def` | a block, as an id into its function's body |
| [`Value`](#value) | `def` | a value, as an id into its function's body |
| [`Instruction`](#instruction) | `def` | an instruction, as an id into its function's body |
| [`Symbol`](#symbol) | `tag` | a function or global, what has an address, a name and attributes |
| [`Stated`](#stated) | `def` | a declaration a call through a value states its callee keeps, as an id into its module (`module.add_stated`) |
| [`Declared`](#declared) | `tag` | the declaration a call trusts its callee to keep: the declaration of the function it names, or the one it states for a callee it reaches through a value |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_INSTRUCTION` | `Instruction` | `0xffffffff` | no instruction: the end of a block's list, past its last or before its first |

## Types

### Function

```mach
pub def Function: u32
```

a function, as an id into its module

### Global

```mach
pub def Global: u32
```

a global, as an id into its module

### Constant

```mach
pub def Constant: u32
```

a constant, as an id into its module

### Block

```mach
pub def Block: u32
```

a block, as an id into its function's body

### Value

```mach
pub def Value: u32
```

a value, as an id into its function's body

### Instruction

```mach
pub def Instruction: u32
```

an instruction, as an id into its function's body

### Symbol

```mach
pub tag Symbol: u8 {
    function: Function;
    global:   Global;
}
```

a function or global, what has an address, a name and attributes

### Stated

```mach
pub def Stated: u32
```

a declaration a call through a value states its callee keeps, as an id into its module (`module.add_stated`)

### Declared

```mach
pub tag Declared: u8 {
    function: Function;
    stated:   Stated;
}
```

the declaration a call trusts its callee to keep: the declaration of the function it names, or the one it states
for a callee it reaches through a value

