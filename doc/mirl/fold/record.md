[mirl](../README.md) / [fold](README.md) / **record**

# mirl.fold.record

the folder's request and result records

Source: [`src/fold/record.mach`](../../../src/fold/record.mach)

Uses types from [`mirl.ir.opcode.check`](../ir/opcode/check.md), [`mirl.ir.type.table`](../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Value`](#value) | `rec` | a constant as the folder reads and gives it, lane by lane |
| [`Operand`](#operand) | `rec` | one constant operand of an operation |
| [`Request`](#request) | `rec` | one operation of the opcode table to evaluate on constants |
| [`Folded`](#folded) | `rec` | the constant results of an operation, owned by the caller until `dnit` |
| [`Error`](#error) | `tag` | why the folder gave no constant |
| [`Outcome`](#outcome) | `tag` | what the folder gives |

| Functions | |
| :--- | :--- |
| [`value_dnit`](#value_dnit) | give back the lists of a value the folder made |
| [`dnit`](#dnit) | give back the results the folder made |

---

## Types

### Value

```mach
pub rec Value {
    type:  Type;
    lanes: Slice[Bits];
}
```

a constant as the folder reads and gives it, lane by lane

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | its type, an integer, a float or a vector of either |
| `lanes` | `Slice[Bits]` | its bits, one per lane of the lane type, a scalar being one lane |

### Operand

```mach
pub rec Operand {
    value:  Value;
    secret: bool;
}
```

one constant operand of an operation

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the constant |
| `secret` | `bool` | the operand is secret |

### Request

```mach
pub rec Request {
    opcode:     Opcode;
    operands:   Slice[Operand];
    immediates: Slice[Immediate];
}
```

one operation of the opcode table to evaluate on constants

lists are borrowed for the call.

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | the operation |
| `operands` | `Slice[Operand]` | its operands in order, the fixed ones then the tail, each holding its type |
| `immediates` | `Slice[Immediate]` | its immediates, one per slot of the row |

### Folded

```mach
pub rec Folded {
    results: Slice[Value];
    secret:  bool;
}
```

the constant results of an operation, owned by the caller until `dnit`

| Field | Type | |
| :--- | :--- | :--- |
| `results` | `Slice[Value]` | one value per result of the row, in order |
| `secret` | `bool` | the results are secret, by the row's secrecy rule |

### Error

```mach
pub tag Error: u8 {
    unfoldable;
    trap:    Trap;
    check:   mirl.ir.opcode.check.Error;
    operand: u32;
    types:   mirl.ir.type.table.Error;
    alloc:   std.allocator.Error;
    nan;
}
```

why the folder gave no constant

| Case | Payload | |
| :--- | :--- | :--- |
| `unfoldable` |  | the row is not evaluated on constants, such as one that reads memory, transfers control or computes an address |
| `trap` | `Trap` | the operation would trap, by this trap of its row |
| `check` | `mirl.ir.opcode.check.Error` | the request breaks this rule of its row |
| `operand` | `u32` | the operand at this position does not hold one lane of bits per lane of its type |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read |
| `alloc` | `std.allocator.Error` | the allocator refused storage for a result |
| `nan` |  | a float result is a nan whose bits the target leaves unspecified or does not state for its format |

### Outcome

```mach
pub tag Outcome: u8 {
    refused: Error;
    folded:  Folded;
}
```

what the folder gives

| Case | Payload | |
| :--- | :--- | :--- |
| `refused` | `Error` | no constant, and why |
| `folded` | `Folded` | the constant results |

## Functions

### value_dnit

```mach
pub fun value_dnit(a: *std.allocator.Allocator, v: Value) err[std.allocator.Error]
```

give back the lists of a value the folder made

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, f: Folded) err[std.allocator.Error]
```

give back the results the folder made

| Parameter | |
| :--- | :--- |
| `a` | the allocator the fold was given |
| `f` | the results |
| **returns** | ok, or the allocator's refusal of the first release that failed |

