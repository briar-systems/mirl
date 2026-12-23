[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **select**

# mirl.target.wasm.select

the wasm instruction each ir operation is at each value type, where it is one

a value type is a class: i32, i64, f32, f64 or v128. an operation that is one
instruction of its operands' class is a row here, by its opcode, with the
instruction of each class it is defined at. a v128 instruction depends on
the lanes it reads as well, so a lanewise operation of simd128 is a row of
its own, by its opcode, with the instruction at each lane type. every row
the simd128 unit states (`mirl.target.wasm.axes`) has its instruction here,
which opening the build checks (`mirl.target.wasm.family`). what
takes more than one instruction, or reads its operands in another order,
is the code emitter's own.

Source: [`src/target/wasm/select.mach`](../../../../src/target/wasm/select.mach)

Uses types from [`mirl.ir.type.table`](../../ir/type/table.md).

| Functions | |
| :--- | :--- |
| [`simple`](#simple) | the one instruction an operation is at a class, none when it is not one |
| [`exchanged`](#exchanged) | the one instruction a compare is at a class with its operands pushed the other way round, none when it is not one |
| [`integer_lane`](#integer_lane) | the lane column of an integer lane of `width` bits, none for a width simd128 does not pack |
| [`column_of`](#column_of) | the lane column of a vector type, none for a type that is no vector or whose lanes simd128 does not pack |
| [`sequenced`](#sequenced) | whether a lanewise operation at a lane column is a sequence of simd128 instructions, as no one instruction computes it, which pushes its operands itself: a product of bytes, through the products of their halves widened to words, an unsigned order of quadwords, as the signed one of both operands with their sign bits flipped, a copysign as a bitselect under the sign bits, and fminnum and fmaxnum as f32x4.min and f32x4.max (f64x2) of each operand with its nan lanes replaced by the other's |
| [`lane_bytes`](#lane_bytes) | the bytes of a lane of a column |
| [`formed`](#formed) | whether the code emitter writes a named form on scalars of an integer width as one instruction: an atomic.sub is the threads proposal's rmw sub at a byte, a half, a word and a long |
| [`lanewise_row`](#lanewise_row) | whether an operation, as the form `named`, is a lanewise row of simd128 at some lane type |
| [`lanewise`](#lanewise) | the one simd128 instruction a lanewise operation, as the form `named`, is at a lane column, none where it is not one |
| [`exact`](#exact) | whether an operation's integer result is exact at a narrow width when its operands are: it sets no bit above the width of its operands |
| [`signed`](#signed) | whether an integer operation reads its operands as signed |
| [`compare`](#compare) | whether an operation is a compare, whose i1 result is exact |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `I32` | `u32` | `0` | the classes, as a row's column |
| `I64` | `u32` | `1` |  |
| `F32` | `u32` | `2` |  |
| `F64` | `u32` | `3` |  |
| `V128` | `u32` | `4` | simd128's vector, whose operations are keyed on their lane type |
| `NO` | `u32` | `0xFFFF_FFFF` | no instruction at the class |
| `LANE_I8` | `u32` | `0` | the lane types of a v128, as a lanewise row's column |
| `LANE_I16` | `u32` | `1` |  |
| `LANE_I32` | `u32` | `2` |  |
| `LANE_I64` | `u32` | `3` |  |
| `LANE_F32` | `u32` | `4` |  |
| `LANE_F64` | `u32` | `5` |  |
| `FORMS` | `[2]AddressForm` | `[2]AddressForm{...}` | the addresses a load or a store reads, as a memarg names them: the address alone at offset 0, and an address plus a constant, the constant the memarg's offset, which the code emitter takes where it fits one (`mirl.target.wasm.code`) |

## Functions

### simple

```mach
pub fun simple(op: Opcode, class: u32) opt[u32]
```

the one instruction an operation is at a class, none when it is not one

### exchanged

```mach
pub fun exchanged(op: Opcode, class: u32) opt[u32]
```

the one instruction a compare is at a class with its operands pushed the other way round, none when it is not one

### integer_lane

```mach
pub fun integer_lane(width: u32) opt[u32]
```

the lane column of an integer lane of `width` bits, none for a width
simd128 does not pack

### column_of

```mach
pub fun column_of(types: *mirl.ir.type.table.Table, ty: Type) opt[u32]
```

the lane column of a vector type, none for a type that is no vector or
whose lanes simd128 does not pack

### sequenced

```mach
pub fun sequenced(op: Opcode, column: u32) bool
```

whether a lanewise operation at a lane column is a sequence of simd128
instructions, as no one instruction computes it, which pushes its operands
itself: a product of bytes, through the products of their halves widened to
words, an unsigned order of quadwords, as the signed one of both operands
with their sign bits flipped, a copysign as a bitselect under the sign bits,
and fminnum and fmaxnum as f32x4.min and f32x4.max (f64x2) of each operand
with its nan lanes replaced by the other's

### lane_bytes

```mach
pub fun lane_bytes(column: u32) u32
```

the bytes of a lane of a column

### formed

```mach
pub fun formed(named: Form, width: u32) bool
```

whether the code emitter writes a named form on scalars of an integer width as one instruction: an atomic.sub is the
threads proposal's rmw sub at a byte, a half, a word and a long. the target's form rows state exactly these
(`mirl.target.wasm.family.served`)

### lanewise_row

```mach
pub fun lanewise_row(op: Opcode, named: Form) bool
```

whether an operation, as the form `named`, is a lanewise row of simd128 at some lane type

### lanewise

```mach
pub fun lanewise(op: Opcode, named: Form, column: u32) opt[u32]
```

the one simd128 instruction a lanewise operation, as the form `named`, is at a lane column, none where it is not one

### exact

```mach
pub fun exact(op: Opcode) bool
```

whether an operation's integer result is exact at a narrow width when its
operands are: it sets no bit above the width of its operands

### signed

```mach
pub fun signed(op: Opcode) bool
```

whether an integer operation reads its operands as signed

### compare

```mach
pub fun compare(op: Opcode) bool
```

whether an operation is a compare, whose i1 result is exact

