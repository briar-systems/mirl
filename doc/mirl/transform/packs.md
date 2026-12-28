[mirl](../README.md) / [transform](README.md) / **packs**

# mirl.transform.packs

what the target's vector units pack for a function: the questions the vector legalisation asks of each run it
packs, asked ahead of it by a pass that forms a vector operation, so nothing it forms is split back into lanes

every question is asked on the function's basis and under the constant time it requires, as the legalisation asks
it (`mirl.target.vector`).

Source: [`src/transform/packs.mach`](../../../src/transform/packs.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`lane_of`](#lane_of) | the lane type of the target's declarations a scalar type is, a float's format written to `format` |
| [`time_of`](#time_of) | how the function requires constant time |
| [`unread`](#unread) | the refusal of a question the target's vector units could not answer |
| [`piece_of`](#piece_of) | the lanes of each piece the function's code splits a vector of `count` lanes of a scalar type into, as every legalisation splits it for the function (`mirl.target.vector.split_for`), zero where it takes them lane by lane |
| [`price_any`](#price_any) | what an operation the function's code computes over `count` packed lanes takes, one unit holding that many lanes of every lane type it reads and gives (`mirl.target.vector.price_any`), lanes of a format the build computes elsewhere asked of as the half precision legalisation computes them (`mirl.target.lowered.price`): the question the vector legalisation asks of each run it packs |
| [`packed_any`](#packed_any) | whether the function's code computes an operation over `count` packed lanes (`price_any`) |
| [`price_formed`](#price_formed) | what an operation a pass forms itself takes over `count` packed lanes (`price_any`): as the form it is made as, or, where no such row states that form, as the narrowest wider one a row does state (`mirl.ir.form.wider`), the opcode itself last, whose row holds for every value of its operands |
| [`scalar_length`](#scalar_length) | the instructions one lane of an operation from `lane` to `to` takes as a scalar (`mirl.target.vector.scalar_length`), one for a type no lane is and for a shift by a known count below the width, which has no count to bound |
| [`shift_form`](#shift_form) | the form a shift by one scalar count is as a vector of lanes of type `ty` each shifted by it, `form.WHOLE` for any other operation |
| [`asked`](#asked) | what a pass asks of the units for an operation it forms in the function |
| [`price_mask`](#price_mask) | what a comparison of `count` lanes of a scalar type and the sign extension of its mask to integer lanes as wide take where the function's code computes them as one operation, or for a format the build computes elsewhere as one operation on the lanes it is compared in and a truncation (`mirl.target.lowered.price_mask`), none where it does not |
| [`served_whole`](#served_whole) | whether the function's code computes an operation of one lane type, a splat or a reduction, over the runs of `count` lanes of it packed |

---

## Functions

### lane_of

```mach
pub fun lane_of(m: *Module, ty: Type, format: *Format) opt[LaneType]
```

the lane type of the target's declarations a scalar type is, a float's format written to `format`

### time_of

```mach
pub fun time_of(c: *Context, f: Function) ConstantTime
```

how the function requires constant time

### unread

```mach
pub fun unread() mirl.pass.refusal.Error
```

the refusal of a question the target's vector units could not answer

### piece_of

```mach
pub fun piece_of(c: *Context, f: Function, ty: Type, count: u32) res[u32, mirl.pass.refusal.Error]
```

the lanes of each piece the function's code splits a vector of `count` lanes of a scalar type into, as every
legalisation splits it for the function (`mirl.target.vector.split_for`), zero where it takes them lane by lane

### price_any

```mach
pub fun price_any(c: *Context, f: Function, code: Opcode, named: Form, lane: Type, to: Type, types: Slice[Type], count: u32) res[opt[Price], mirl.pass.refusal.Error]
```

what an operation the function's code computes over `count` packed lanes takes, one unit holding that many lanes of
every lane type it reads and gives (`mirl.target.vector.price_any`), lanes of a format the build computes elsewhere
asked of as the half precision legalisation computes them (`mirl.target.lowered.price`): the question the vector
legalisation asks of each run it packs

| Parameter | |
| :--- | :--- |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type it reads |
| `to` | the lane type it gives, lane for any but a conversion |
| `types` | every lane type it reads and gives, at most four |
| `count` | the lanes of the run |
| **returns** | what it takes, none where the code does not compute it packed |

### packed_any

```mach
pub fun packed_any(c: *Context, f: Function, code: Opcode, named: Form, lane: Type, to: Type, types: Slice[Type], count: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes an operation over `count` packed lanes (`price_any`)

### price_formed

```mach
pub fun price_formed(c: *Context, f: Function, code: Opcode, named: Form, lane: Type, to: Type, types: Slice[Type], count: u32) res[opt[Price], mirl.pass.refusal.Error]
```

what an operation a pass forms itself takes over `count` packed lanes (`price_any`): as the form it is made as, or,
where no such row states that form, as the narrowest wider one a row does state (`mirl.ir.form.wider`), the opcode
itself last, whose row holds for every value of its operands

| Parameter | |
| :--- | :--- |
| `named` | the form the pass makes the operation as, `form.WHOLE` for the opcode itself |

### scalar_length

```mach
pub fun scalar_length(c: *Context, f: Function, code: Opcode, named: Form, lane: Type, to: Type) res[u32, mirl.pass.refusal.Error]
```

the instructions one lane of an operation from `lane` to `to` takes as a scalar (`mirl.target.vector.scalar_length`),
one for a type no lane is and for a shift by a known count below the width, which has no count to bound

| Parameter | |
| :--- | :--- |
| `named` | the form the operation is as a vector of such lanes |

### shift_form

```mach
pub fun shift_form(c: *Context, b: *Body, code: Opcode, ty: Type, count: Value) Form
```

the form a shift by one scalar count is as a vector of lanes of type `ty` each shifted by it, `form.WHOLE` for any
other operation

### asked

```mach
pub fun asked(c: *Context, f: Function) Asked
```

what a pass asks of the units for an operation it forms in the function. in a function that requires constant time
every rule serving the operation must also depend on no value under the modes its code is read under
(`mirl.target.vector.untimed`): a rule timed only relative to the lanes may still move a value the loop held none of,
as a reduction's lane moves do, and selection may take any rule whose guard holds

### price_mask

```mach
pub fun price_mask(c: *Context, f: Function, code: Opcode, lane: Type, count: u32) res[opt[Price], mirl.pass.refusal.Error]
```

what a comparison of `count` lanes of a scalar type and the sign extension of its mask to integer lanes as wide take
where the function's code computes them as one operation, or for a format the build computes elsewhere as one
operation on the lanes it is compared in and a truncation (`mirl.target.lowered.price_mask`), none where it does not

### served_whole

```mach
pub fun served_whole(c: *Context, f: Function, code: Opcode, named: Form, ty: Type, count: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes an operation of one lane type, a splat or a reduction, over the runs of
`count` lanes of it packed

