[mirl](../README.md) / [ir](README.md) / **value**

# mirl.ir.value

values: what an instruction operand or a branch argument names

the ir is in ssa form. a value is defined once, by a block parameter, an
instruction result or a constant, and its use list names every instruction
that uses it, once per use, so replacing it reaches every use.

Source: [`src/ir/value.mach`](../../../src/ir/value.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Parameter`](#parameter) | `rec` | a block parameter's place |
| [`Output`](#output) | `rec` | an instruction result's place |
| [`Def`](#def) | `tag` | what defines a value |
| [`Use`](#use) | `rec` | a use of a value: the instruction and the operand or edge argument of it that names the value, so taking another use out moves this one's entry by its own back-pointer |
| [`Declaration`](#declaration) | `rec` | what a block parameter is declared as |
| [`ValueData`](#valuedata) | `rec` | one value |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPERAND` | `u32` | `0xffffffff` | the edge of a use that is an operand |

## Types

### Parameter

```mach
pub rec Parameter {
    block: Block;
    index: u32;
}
```

a block parameter's place

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | the block |
| `index` | `u32` | its position among the block's parameters |

### Output

```mach
pub rec Output {
    instruction: Instruction;
    index:       u32;
}
```

an instruction result's place

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `index` | `u32` | its position among the instruction's results |

### Def

```mach
pub tag Def: u8 {
    parameter: Parameter;
    result:    Output;
    constant:  Constant;
    removed;
}
```

what defines a value

| Case | Payload | |
| :--- | :--- | :--- |
| `parameter` | `Parameter` | a block parameter |
| `result` | `Output` | an instruction result |
| `constant` | `Constant` | a constant of the module |
| `removed` |  | nothing, since the parameter or instruction that defined it was removed |

### Use

```mach
pub rec Use {
    instruction: Instruction;
    edge:        u32;
    index:       u32;
}
```

a use of a value: the instruction and the operand or edge argument of it that
names the value, so taking another use out moves this one's entry by its own
back-pointer

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `edge` | `u32` | the position of the edge whose argument names the value, or `OPERAND` for an operand |
| `index` | `u32` | the operand's or argument's position |

### Declaration

```mach
pub rec Declaration {
    type:   Type;
    secret: bool;
    name:   opt[View];
}
```

what a block parameter is declared as

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | its type |
| `secret` | `bool` | it is secret |
| `name` | `opt[View]` | the name the text form prints it by, or none, which is copied |

### ValueData

```mach
pub rec ValueData {
    type:   Type;
    secret: bool;
    def:    Def;
    uses:   Growing[Use];
    bound:  std.collections.vector.Vector[u32];
    name:   opt[View];
}
```

one value

its secrecy is stated once, here: a parameter as declared, a result by its
opcode row's secrecy rule when it is made, and a constant public.

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | its type |
| `secret` | `bool` | it is secret |
| `def` | `Def` | what defines it |
| `uses` | `Growing[Use]` | every operand and argument that names it, a list in its body's pool. each operand and argument holds the position of its entry and each entry the operand or argument, and an entry taken out takes the last one in its place, so the order is the edits' and means nothing |
| `bound` | `std.collections.vector.Vector[u32]` | the position in the body of every value binding record that reads it. a record is no use |
| `name` | `opt[View]` | the name the text form prints it by, owned by its module, or none. it carries no meaning, and a constant's value prints as the constant |

