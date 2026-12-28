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
| [`packed_any`](#packed_any) | whether the function's code computes an operation over `count` packed lanes, one unit holding that many lanes of every lane type it reads and gives (`mirl.target.vector.packed_any`), lanes of a format the build computes elsewhere asked of as the half precision legalisation computes them (`mirl.target.lowered.packed`): the question the vector legalisation asks of each run it packs, and with `direct` also that no row is expanded (`mirl.target.vector.direct`), the question of an operation a pass forms itself |
| [`asked`](#asked) | what a pass asks of the units for an operation it forms in the function, with `direct` by a row that is not expanded |
| [`mask_widened`](#mask_widened) | whether the function's code computes a comparison of `count` lanes of a scalar type and the sign extension of its mask to integer lanes as wide as one operation, by a row that is not expanded, or for a format the build computes elsewhere as one operation on the lanes it is compared in and a truncation (`mirl.target.lowered.mask_lanes`) |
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

### packed_any

```mach
pub fun packed_any(c: *Context, f: Function, code: Opcode, named: Form, lane: Type, to: Type, types: Slice[Type], count: u32, direct: bool) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes an operation over `count` packed lanes, one unit holding that many lanes of every
lane type it reads and gives (`mirl.target.vector.packed_any`), lanes of a format the build computes elsewhere asked of
as the half precision legalisation computes them (`mirl.target.lowered.packed`): the question the vector legalisation
asks of each run it packs, and with `direct` also that no row is expanded (`mirl.target.vector.direct`), the question of
an operation a pass forms itself

| Parameter | |
| :--- | :--- |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type it reads |
| `to` | the lane type it gives, lane for any but a conversion |
| `types` | every lane type it reads and gives, at most four |
| `count` | the lanes of the run |
| `direct` | whether an expanded row is refused |

### asked

```mach
pub fun asked(c: *Context, f: Function, direct: bool) Asked
```

what a pass asks of the units for an operation it forms in the function, with `direct` by a row that is not expanded.
in a function that requires constant time every rule serving the operation must also depend on no value under the
modes its code is read under (`mirl.target.vector.untimed`): a rule timed only relative to the lanes may still move a
value the loop held none of, as a reduction's lane moves do, and selection may take any rule whose guard holds

### mask_widened

```mach
pub fun mask_widened(c: *Context, f: Function, code: Opcode, lane: Type, count: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes a comparison of `count` lanes of a scalar type and the sign extension of its mask
to integer lanes as wide as one operation, by a row that is not expanded, or for a format the build computes elsewhere
as one operation on the lanes it is compared in and a truncation (`mirl.target.lowered.mask_lanes`)

### served_whole

```mach
pub fun served_whole(c: *Context, f: Function, code: Opcode, named: Form, ty: Type, count: u32) res[bool, mirl.pass.refusal.Error]
```

whether the function's code computes an operation of one lane type, a splat or a reduction, over the runs of
`count` lanes of it packed

