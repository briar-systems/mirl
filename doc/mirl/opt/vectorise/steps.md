[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **steps**

# mirl.opt.vectorise.steps

operands and lane mappings for planned steps

Source: [`src/opt/vectorise/steps.mach`](../../../../src/opt/vectorise/steps.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`made_of`](#made_of) | the vector a scalar value stands as, none where none was made |
| [`note`](#note) | note that value `to` of the vector loop stands for value `from` of the scalar one |
| [`loaded`](#loaded) | whether a value is a load's result of the latch |
| [`valid`](#valid) | whether a source is one the vector loop can give: a step, a constant, a ramp, a load's result, whose vector it loads, a value the loop does not define, which a splat gives every lane, or any where all are given (`Accesses.given`) |
| [`push_step`](#push_step) | add a step to the plan, answering its position (`vector.push` answers the new length) |
| [`stand`](#stand) | say that step `k` of the plan stands for value `v` of the latch, answering that it does (true) |
| [`stand_by`](#stand_by) | say that `s`, a step of the plan or a load's result, stands for value `v` of the latch, answering that it does (true) |
| [`counted_by`](#counted_by) | the constant a value is the stepping parameter plus, as a lanewise operation reads it: zero for the parameter, one for its step, none for any other value |
| [`ramp_of`](#ramp_of) | the constant a value is the stepping parameter plus, wrapped to the value's own type, as a lanewise operation reads it: what `counted_by` answers of the value, or of the operand of a truncation of the latch whose result it is, since a truncation of the parameter plus a constant is that sum wrapped to the narrower type, which is what lane k of the ramp at the narrower lane holds |
| [`ramp_fits`](#ramp_fits) | whether every lane of the stepping parameter plus `offset` fits an integer of `bits`, unsigned or signed, on every trip: the parameter's span is known (`Counter`) and its greatest value plus the offset is within the integer's range |
| [`operand_source`](#operand_source) | the operand a step reads for a scalar of the latch: the lanes of the stepping parameter where it counts by it, directly or truncated (`ramp_of`), at its own type, and otherwise `source_of`'s |
| [`source_of`](#source_of) | what the vector loop reads for a scalar of the latch: the step or the load standing for it, or the value itself |
| [`source_type`](#source_type) | the scalar type of a source's lanes (`held_of`) |
| [`narrow`](#narrow) | the steps that form narrowing `code` of `s` from `from` to `to` (`shrink`), answering the last, none where no way is computed packed |
| [`widen`](#widen) | the steps that form conversion `code` of `s` from `from` to `to` (`route`), answering the last, none where no way is computed packed |

---

## Functions

### made_of

```mach
pub fun made_of(m: *Made, v: Value) opt[Value]
```

the vector a scalar value stands as, none where none was made

### note

```mach
pub fun note(m: *Made, from: Value, to: Value) err[mirl.pass.refusal.Error]
```

note that value `to` of the vector loop stands for value `from` of the scalar one

### loaded

```mach
pub fun loaded(acc: *Accesses, v: Value) bool
```

whether a value is a load's result of the latch

### valid

```mach
pub fun valid(x: *Run, n: u32, acc: *Accesses, s: Source) bool
```

whether a source is one the vector loop can give: a step, a constant, a ramp, a load's result, whose vector it loads,
a value the loop does not define, which a splat gives every lane, or any where all are given (`Accesses.given`)

### push_step

```mach
pub fun push_step(p: *Plan, s: Step) res[u32, mirl.pass.refusal.Error]
```

add a step to the plan, answering its position (`vector.push` answers the new length)

### stand

```mach
pub fun stand(p: *Plan, v: Value, k: u32) res[bool, mirl.pass.refusal.Error]
```

say that step `k` of the plan stands for value `v` of the latch, answering that it does (true)

### stand_by

```mach
pub fun stand_by(p: *Plan, v: Value, s: Source) res[bool, mirl.pass.refusal.Error]
```

say that `s`, a step of the plan or a load's result, stands for value `v` of the latch, answering that it does (true)

### counted_by

```mach
pub fun counted_by(acc: *Accesses, v: Value) opt[u64]
```

the constant a value is the stepping parameter plus, as a lanewise operation reads it: zero for the parameter, one
for its step, none for any other value

### ramp_of

```mach
pub fun ramp_of(x: *Run, acc: *Accesses, v: Value) opt[u64]
```

the constant a value is the stepping parameter plus, wrapped to the value's own type, as a lanewise operation reads
it: what `counted_by` answers of the value, or of the operand of a truncation of the latch whose result it is, since
a truncation of the parameter plus a constant is that sum wrapped to the narrower type, which is what lane k of the
ramp at the narrower lane holds

### ramp_fits

```mach
pub fun ramp_fits(acc: *Accesses, offset: u64, bits: u32, signed: bool) bool
```

whether every lane of the stepping parameter plus `offset` fits an integer of `bits`, unsigned or signed, on every
trip: the parameter's span is known (`Counter`) and its greatest value plus the offset is within the integer's range

### operand_source

```mach
pub fun operand_source(x: *Run, acc: *Accesses, p: *Plan, v: Value) Source
```

the operand a step reads for a scalar of the latch: the lanes of the stepping parameter where it counts by it,
directly or truncated (`ramp_of`), at its own type, and otherwise `source_of`'s

### source_of

```mach
pub fun source_of(p: *Plan, v: Value) Source
```

what the vector loop reads for a scalar of the latch: the step or the load standing for it, or the value itself

### source_type

```mach
pub fun source_type(x: *Run, p: *Plan, s: Source) Type
```

the scalar type of a source's lanes (`held_of`)

### narrow

```mach
pub fun narrow(x: *Run, p: *Plan, code: Opcode, s: Source, from: Type, to: Type, c: u32, origin: Instruction) res[opt[u32], mirl.pass.refusal.Error]
```

the steps that form narrowing `code` of `s` from `from` to `to` (`shrink`), answering the last, none where no way is
computed packed

### widen

```mach
pub fun widen(x: *Run, p: *Plan, code: Opcode, s: Source, from: Type, to: Type, c: u32, origin: Instruction) res[opt[u32], mirl.pass.refusal.Error]
```

the steps that form conversion `code` of `s` from `from` to `to` (`route`), answering the last, none where no way
is computed packed

