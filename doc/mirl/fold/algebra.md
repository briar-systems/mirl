[mirl](../README.md) / [fold](README.md) / **algebra**

# mirl.fold.algebra

the algebra of an opcode, as its row states it (`mirl.ir.opcode.algebra`)

Source: [`src/fold/algebra.mach`](../../../src/fold/algebra.mach)

| Functions | |
| :--- | :--- |
| [`algebra`](#algebra) | the algebra of an opcode's row, unstated when the opcode names no row |
| [`op`](#op) | the operation an opcode's row is, unstated when the opcode names no row |
| [`counts`](#counts) | whether an operation is a count of bits of its operand |
| [`single_bit`](#single_bit) | whether an operation is exact on single bits held as 0 or 1: its operands read at any wider width give the result of one bit, 0 or 1, with nothing to truncate |

---

## Functions

### algebra

```mach
pub fun algebra(op: Opcode) Algebra
```

the algebra of an opcode's row, unstated when the opcode names no row

### op

```mach
pub fun op(code: Opcode) Op
```

the operation an opcode's row is, unstated when the opcode names no row

### counts

```mach
pub fun counts(op: Op) bool
```

whether an operation is a count of bits of its operand

### single_bit

```mach
pub fun single_bit(code: Opcode) bool
```

whether an operation is exact on single bits held as 0 or 1: its operands
read at any wider width give the result of one bit, 0 or 1, with nothing to
truncate. the bitwise and, or and exclusive or are, and so is a comparison
that reads its operands as unsigned

