[mirl](../README.md) / [transform](README.md) / **pool**

# mirl.transform.pool

target decisions for pooled constants

Source: [`src/transform/pool.mach`](../../../src/transform/pool.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Form`](#form) | `rec` | how a pooled constant is laid out for its name: its lanes, one for a float |
| [`Pooled`](#pooled) | `rec` | a pooled constant an instruction reads |

| Functions | |
| :--- | :--- |
| [`typed`](#typed) | |
| [`made`](#made) | whether value `x` of function `f` is a constant the target makes with an instruction or more at each read in place of loading it, which constant hoisting carries through a loop as it does a loaded one: a zero of a format or unit that states its constants zeroed, and any but a zero of one that states them made, as aarch64 builds a double in a general register and moves it |
| [`constant_of`](#constant_of) | the constant a value of function `f` stands for, where it is one the target loads and every lane of it has bits |
| [`loads`](#loads) | whether value `x` of function `f` is a constant the pass reads from read-only data at each use, which constant hoisting carries through a loop |

---

## Types

### Form

```mach
pub rec Form {
    lane:   Lane;
    lanes:  u32;
    vector: bool;
}
```

how a pooled constant is laid out for its name: its lanes, one for a float

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `Lane` | each lane's type |
| `lanes` | `u32` | how many |
| `vector` | `bool` | it is a vector, named by its lanes |

### Pooled

```mach
pub rec Pooled {
    value:    Value;
    constant: Constant;
    form:     Form;
    type:     Type;
}
```

a pooled constant an instruction reads

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the value that stands for it |
| `constant` | `Constant` | the constant |
| `form` | `Form` | how it is laid out for its name |
| `type` | `Type` | its type |

## Functions

### typed

```mach
pub fun typed(e: mirl.ir.type.table.Error) mirl.pass.refusal.Error
```

### made

```mach
pub fun made(c: *Context, f: Function, b: *Body, x: Value) res[bool, mirl.pass.refusal.Error]
```

whether value `x` of function `f` is a constant the target makes with an
instruction or more at each read in place of loading it, which constant
hoisting carries through a loop as it does a loaded one: a zero of a format
or unit that states its constants zeroed, and any but a zero of one that
states them made, as aarch64 builds a double in a general register and moves
it. a zero of such a one is an operand of its compares and stores

### constant_of

```mach
pub fun constant_of(c: *Context, f: Function, b: *Body, x: Value) res[opt[Pooled], mirl.pass.refusal.Error]
```

the constant a value of function `f` stands for, where it is one the target
loads and every lane of it has bits

### loads

```mach
pub fun loads(c: *Context, f: Function, b: *Body, x: Value) res[bool, mirl.pass.refusal.Error]
```

whether value `x` of function `f` is a constant the pass reads from read-only
data at each use, which constant hoisting carries through a loop

