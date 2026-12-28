[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **route**

# mirl.opt.vectorise.route

target support for packed operations and masks

Source: [`src/opt/vectorise/route.mach`](../../../../src/opt/vectorise/route.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`condition_bits`](#condition_bits) | the bits of the lanes a condition's mask is formed at: those a comparison compares, or for an `and`, `or` or `xor` of two conditions or a `not` of one, a condition of one bit, those its operands' masks are formed at, which must be the same, so the masks combine lane for lane (an extracted search's chain of tests, `extract`) |
| [`lane_bits`](#lane_bits) | the bits one lane of a scalar type takes, zero for a type no lane is |
| [`integer_type`](#integer_type) | the integer type of a width |
| [`served_step`](#served_step) | whether the function's code computes a step of the vector loop packed, as the vector legalisation takes it at `c` lanes: over the runs of its widest lane type, of two as wide the one of shorter pieces, each run a whole piece of its result, or for a narrowing a part of one the runs are joined into (`joined`), each operand's run cut from the piece holding it by a packed shuffle where that piece is wider, and a unit computing the operation over the run by a row that is not expanded, but for a saturating conversion, whose scalar form is as many instructions a lane wherever its row is expanded |
| [`compare_served`](#compare_served) | whether the function's code computes a comparison of `c` lanes of `compared` and the sign extension of its mask to `wide`, integer lanes as wide, packed: as one operation where a unit widens its masks (`mirl.transform.packs.mask_widened`), and otherwise the comparison giving a vector of conditions and its extension, each a step `served_step` answers |
| [`conversion`](#conversion) | whether an operation widens each lane or converts it from an integer: a zero or sign extension, an integer's conversion to a float, or a float's to a wider one |
| [`narrowing`](#narrowing) | whether an operation converts each lane to one that need not hold its value: a truncation of an integer, the rounding of a float to a narrower one, or a float's saturating conversion to an integer |
| [`comparison`](#comparison) | whether an operation compares two values lane by lane, giving a condition of each lane |
| [`signed_of`](#signed_of) | the signed comparison an unsigned one is of its operands with their sign bits flipped, none for any other, since flipping the sign bit maps the unsigned order onto the signed one |
| [`extension_of`](#extension_of) | the extension of the kind a conversion reads its operand as: zero for an unsigned one, sign for a signed one |
| [`route`](#route) | how a conversion `code` from `from` to `to` is formed at `c` lanes, none where no way is computed packed: by itself, or through a wider integer, the extension of the kind the conversion reads (`extension_of`), itself formed the same way, and then the conversion from that integer |
| [`exit_tested`](#exit_tested) | the lanes an exit's mask of `c` lanes is tested whether any is set at: whether a lane is set is blind to how the vector is cut into lanes, so a mask of lanes narrower than 32 bits is read as one of 32 bit lanes where it holds whole ones, the narrowest lane every target compares without widening the reduction first |

---

## Functions

### condition_bits

```mach
pub fun condition_bits(x: *Run, v: Value, depth: u32) u32
```

the bits of the lanes a condition's mask is formed at: those a comparison compares, or for an `and`, `or` or `xor`
of two conditions or a `not` of one, a condition of one bit, those its operands' masks are formed at, which must be
the same, so the masks combine lane for lane (an extracted search's chain of tests, `extract`). zero for any other
value

### lane_bits

```mach
pub fun lane_bits(x: *Run, ty: Type) u32
```

the bits one lane of a scalar type takes, zero for a type no lane is

### integer_type

```mach
pub fun integer_type(x: *Run, bits: u32) res[Type, mirl.pass.refusal.Error]
```

the integer type of a width

### served_step

```mach
pub fun served_step(x: *Run, code: Opcode, lane: Type, to: Type, operands: Slice[Type], result: Type, c: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes a step of the vector loop packed, as the vector legalisation takes it at `c`
lanes: over the runs of its widest lane type, of two as wide the one of shorter pieces, each run a whole piece of its
result, or for a narrowing a part of one the runs are joined into (`joined`), each operand's run cut from the piece
holding it by a packed shuffle where that piece is wider, and a unit computing the operation over the run by a row
that is not expanded, but for a saturating conversion, whose scalar form is as many instructions a lane wherever its
row is expanded

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `code` | the operation |
| `lane` | the lane type it reads |
| `to` | the lane type it gives, lane for any but a conversion |
| `operands` | the lane types of its operands, at most three |
| `result` | the lane type of its result |
| `c` | the lanes |

### compare_served

```mach
pub fun compare_served(x: *Run, code: Opcode, compared: Type, wide: Type, condition: Type, c: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes a comparison of `c` lanes of `compared` and the sign extension of its mask to
`wide`, integer lanes as wide, packed: as one operation where a unit widens its masks
(`mirl.transform.packs.mask_widened`), and otherwise the comparison giving a vector of conditions and its extension,
each a step `served_step` answers

### conversion

```mach
pub fun conversion(op: Opcode) bool
```

whether an operation widens each lane or converts it from an integer: a zero or sign extension, an integer's
conversion to a float, or a float's to a wider one

### narrowing

```mach
pub fun narrowing(op: Opcode) bool
```

whether an operation converts each lane to one that need not hold its value: a truncation of an integer, the rounding
of a float to a narrower one, or a float's saturating conversion to an integer

### comparison

```mach
pub fun comparison(op: Opcode) bool
```

whether an operation compares two values lane by lane, giving a condition of each lane

### signed_of

```mach
pub fun signed_of(op: Opcode) opt[Opcode]
```

the signed comparison an unsigned one is of its operands with their sign bits flipped, none for any other, since
flipping the sign bit maps the unsigned order onto the signed one

### extension_of

```mach
pub fun extension_of(code: Opcode) Opcode
```

the extension of the kind a conversion reads its operand as: zero for an unsigned one, sign for a signed one

### route

```mach
pub fun route(x: *Run, code: Opcode, from: Type, to: Type, c: u32, depth: u32) res[opt[Via], mirl.pass.refusal.Error]
```

how a conversion `code` from `from` to `to` is formed at `c` lanes, none where no way is computed packed: by itself,
or through a wider integer, the extension of the kind the conversion reads (`extension_of`), itself formed the same
way, and then the conversion from that integer. an extension of an extension of one kind is that extension, and a
float conversion of an integer's value-keeping extension gives what the conversion of the integer gives, since its
result depends on the value alone. an extension goes through a width below `to`'s, a float conversion through one
up to 64 bits, the widest first, and an unsigned float conversion through the signed one first, exact since a zero
extension to a wider integer is never negative

### exit_tested

```mach
pub fun exit_tested(x: *Run, e: Exit, c: u32) res[Tested, mirl.pass.refusal.Error]
```

the lanes an exit's mask of `c` lanes is tested whether any is set at: whether a lane is set is blind to how the
vector is cut into lanes, so a mask of lanes narrower than 32 bits is read as one of 32 bit lanes where it holds
whole ones, the narrowest lane every target compares without widening the reduction first

