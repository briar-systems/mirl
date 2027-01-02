[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **route**

# mirl.opt.vectorise.route

target support for packed operations and masks

Source: [`src/opt/vectorise/route.mach`](../../../../src/opt/vectorise/route.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`condition_bits`](#condition_bits) | the bits of the lanes a condition's mask is formed at: those a comparison compares (`held_of`), or for an `and`, `or` or `xor` of two conditions or a `not` of one, a condition of one bit, those its operands' masks are formed at, which must be the same, so the masks combine lane for lane (an extracted search's chain of tests, `extract`) |
| [`lane_bits`](#lane_bits) | the bits one lane of a scalar type takes, zero for a type no lane is |
| [`integer_type`](#integer_type) | the integer type of a width |
| [`length_formed`](#length_formed) | the instructions a step of the vector loop takes over its `c` lanes, as the vector legalisation takes it: over the runs of its widest lane type, of two as wide the one of shorter pieces, each run a whole piece of its result, or for a narrowing a part of one the runs are joined into (`length_joined`), each operand's run cut from the piece holding it by a packed shuffle where that piece is wider, and a unit computing the operation over the run (`mirl.transform.packs.price_formed`) |
| [`length_step`](#length_step) | the instructions a step of the vector loop takes as the opcode itself (`length_formed`) |
| [`served_as`](#served_as) | whether the function's code computes a step of the vector loop packed in form `named` (`length_formed`) |
| [`served_step`](#served_step) | whether the function's code computes a step of the vector loop packed as the opcode itself (`length_formed`) |
| [`length_compare`](#length_compare) | the instructions a comparison of `c` lanes of `compared` and the sign extension of its mask to `wide`, integer lanes as wide, take packed: those of one operation where a unit widens its masks (`mirl.transform.packs.price_mask`), and otherwise those of the comparison giving a vector of conditions and of its extension, each a step (`length_step`) |
| [`conversion`](#conversion) | whether an operation widens each lane or converts it from an integer: a zero or sign extension, an integer's conversion to a float, or a float's to a wider one |
| [`narrowing`](#narrowing) | whether an operation converts each lane to one that need not hold its value: a truncation of an integer, the rounding of a float to a narrower one, or a float's saturating conversion to an integer |
| [`comparison`](#comparison) | whether an operation compares two values lane by lane, giving a condition of each lane |
| [`signed_of`](#signed_of) | the signed comparison an unsigned one is of its operands with their sign bits flipped, none for any other, since flipping the sign bit maps the unsigned order onto the signed one |
| [`extension_of`](#extension_of) | the extension of the kind a conversion reads its operand as: zero for an unsigned one, sign for a signed one |
| [`route`](#route) | how a conversion `code` from `from` to `to` is formed at `c` lanes in the fewest instructions, none where no way is computed packed: by itself, or through a wider integer, the extension of the kind the conversion reads (`extension_of`), itself formed the same way, and then the conversion from that integer |
| [`exit_tested`](#exit_tested) | the lanes an exit's mask of `c` lanes is tested whether any is set at: whether a lane is set is blind to how the vector is cut into lanes, so a mask of lanes narrower than 32 bits is read as one of 32 bit lanes where it holds whole ones, the narrowest lane every target compares without widening the reduction first |

---

## Functions

### condition_bits

```mach
pub fun condition_bits(x: *Run, v: Value, depth: u32) u32
```

the bits of the lanes a condition's mask is formed at: those a comparison compares (`held_of`), or for an `and`,
`or` or `xor` of two conditions or a `not` of one, a condition of one bit, those its operands' masks are formed at,
which must be the same, so the masks combine lane for lane (an extracted search's chain of tests, `extract`). zero
for any other value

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

### length_formed

```mach
pub fun length_formed(x: *Run, code: Opcode, named: Form, lane: Type, to: Type, operands: Slice[Type], result: Type, c: u32) res[opt[u32], mirl.pass.refusal.Error]
```

the instructions a step of the vector loop takes over its `c` lanes, as the vector legalisation takes it: over the
runs of its widest lane type, of two as wide the one of shorter pieces, each run a whole piece of its result, or for a
narrowing a part of one the runs are joined into (`length_joined`), each operand's run cut from the piece holding it by a
packed shuffle where that piece is wider, and a unit computing the operation over the run
(`mirl.transform.packs.price_formed`). each run takes what the operation's row states, each cut what the row of the
shuffle that cuts it states (`length_shuffled`), and the run at the front of a piece is that piece, cut for nothing

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `code` | the operation |
| `named` | the form its vector is, `form.WHOLE` for the opcode itself |
| `lane` | the lane type it reads |
| `to` | the lane type it gives, lane for any but a conversion |
| `operands` | the lane types of its operands, at most three |
| `result` | the lane type of its result |
| `c` | the lanes |
| **returns** | how many, none where the function's code does not compute the step packed |

### length_step

```mach
pub fun length_step(x: *Run, code: Opcode, lane: Type, to: Type, operands: Slice[Type], result: Type, c: u32) res[opt[u32], mirl.pass.refusal.Error]
```

the instructions a step of the vector loop takes as the opcode itself (`length_formed`)

### served_as

```mach
pub fun served_as(x: *Run, code: Opcode, named: Form, lane: Type, to: Type, operands: Slice[Type], result: Type, c: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes a step of the vector loop packed in form `named` (`length_formed`)

### served_step

```mach
pub fun served_step(x: *Run, code: Opcode, lane: Type, to: Type, operands: Slice[Type], result: Type, c: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes a step of the vector loop packed as the opcode itself (`length_formed`)

### length_compare

```mach
pub fun length_compare(x: *Run, code: Opcode, compared: Type, wide: Type, condition: Type, c: u32) res[opt[u32], mirl.pass.refusal.Error]
```

the instructions a comparison of `c` lanes of `compared` and the sign extension of its mask to `wide`, integer lanes
as wide, take packed: those of one operation where a unit widens its masks (`mirl.transform.packs.price_mask`), and
otherwise those of the comparison giving a vector of conditions and of its extension, each a step (`length_step`).
none where the function's code does not compute them packed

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

how a conversion `code` from `from` to `to` is formed at `c` lanes in the fewest instructions, none where no way is
computed packed: by itself, or through a wider integer, the extension of the kind the conversion reads
(`extension_of`), itself formed the same way, and then the conversion from that integer. an extension of an extension
of one kind is that extension, and a float conversion of an integer's value-keeping extension gives what the
conversion of the integer gives, since its result depends on the value alone. an extension goes through a width below
`to`'s, a float conversion through one up to 64 bits, and an unsigned float conversion through the signed one too,
exact since a zero extension to a wider integer is never negative. of ways as short, the conversion itself comes
first and then the widest integer

### exit_tested

```mach
pub fun exit_tested(x: *Run, e: Exit, c: u32) res[Tested, mirl.pass.refusal.Error]
```

the lanes an exit's mask of `c` lanes is tested whether any is set at: whether a lane is set is blind to how the
vector is cut into lanes, so a mask of lanes narrower than 32 bits is read as one of 32 bit lanes where it holds
whole ones, the narrowest lane every target compares without widening the reduction first

