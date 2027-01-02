[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **base**

# mirl.opt.vectorise.base

queries shared by vector analysis and emission

Source: [`src/opt/vectorise/base.mach`](../../../../src/opt/vectorise/base.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.target.remark`](../../target/remark.md).

| Functions | |
| :--- | :--- |
| [`body_of`](#body_of), [`no_values`](#no_values), [`no_immediates`](#no_immediates) | |
| [`remark_of`](#remark_of) | the remark that `missed` was missed of loop `n` for `cause`, about the branch that ends its header |
| [`declined`](#declined) | give the remark that loop `n` stays scalar for `cause`, and answer that the pass does not take it |
| [`outside`](#outside) | whether value `v` stands outside loop `n`: a constant, or a parameter or result of a block the loop does not hold |
| [`read_only_by`](#read_only_by) | whether every use of a value is by instruction `i` |
| [`settled`](#settled) | whether an operand of a step is the same vector each trip of loop `n`: a constant, a value the loop does not define, or a step of nothing else, which the loop makes once, ahead of it |
| [`idle`](#idle) | whether an instruction reads or writes no memory, never stops the program and nothing reads its results, so a copy of the loop may go without it |
| [`plain`](#plain) | whether an instruction carries nothing the pass may not copy or drop: no volatile or kept mark |
| [`scalar`](#scalar) | whether a type is a scalar integer or float, the types an element of a stream may be |
| [`held_of`](#held_of) | the type the lanes of scalar `v` are held at: its own, and a byte for an i1, each lane 0 or 1, which is what memory holds of one (doc/ir.md, section 2.1) |
| [`truth`](#truth) | whether a scalar is an i1 |
| [`unlaned`](#unlaned) | why value `v`, which an access loads or stores, can be no lane of a vector, none where it can |
| [`in_ops`](#in_ops) | whether instruction `i` is one of the latch's operations the vector loop carries |
| [`op_of`](#op_of) | the instruction of the latch whose one result a value is, none for any other value |
| [`push`](#push) | add an entry to a list |

---

## Functions

### body_of

```mach
pub fun body_of(x: *Run) *Body
```

### no_values

```mach
pub fun no_values() Slice[Value]
```

### no_immediates

```mach
pub fun no_immediates() Slice[Immediate]
```

### remark_of

```mach
pub fun remark_of(x: *Run, n: u32, missed: mirl.target.remark.Missed, cause: mirl.target.remark.Cause) mirl.target.remark.Remark
```

the remark that `missed` was missed of loop `n` for `cause`, about the branch that ends its header

### declined

```mach
pub fun declined(x: *Run, n: u32, cause: mirl.target.remark.Cause) res[bool, mirl.pass.refusal.Error]
```

give the remark that loop `n` stays scalar for `cause`, and answer that the pass does not take it. a search extracted
from a loop is given none, as it is no loop of the source and goes again where it is not taken

### outside

```mach
pub fun outside(x: *Run, n: u32, v: Value) bool
```

whether value `v` stands outside loop `n`: a constant, or a parameter or result of a block the loop does not hold

### read_only_by

```mach
pub fun read_only_by(b: *Body, v: Value, i: Instruction) bool
```

whether every use of a value is by instruction `i`

### settled

```mach
pub fun settled(x: *Run, n: u32, p: *Plan, src: Source) bool
```

whether an operand of a step is the same vector each trip of loop `n`: a constant, a value the loop does not define, or
a step of nothing else, which the loop makes once, ahead of it

### idle

```mach
pub fun idle(x: *Run, i: Instruction) bool
```

whether an instruction reads or writes no memory, never stops the program and nothing reads its results, so a copy of
the loop may go without it

### plain

```mach
pub fun plain(b: *Body, i: Instruction) bool
```

whether an instruction carries nothing the pass may not copy or drop: no volatile or kept mark

### scalar

```mach
pub fun scalar(x: *Run, ty: Type) bool
```

whether a type is a scalar integer or float, the types an element of a stream may be

### held_of

```mach
pub fun held_of(x: *Run, v: Value) Type
```

the type the lanes of scalar `v` are held at: its own, and a byte for an i1, each lane 0 or 1, which is what memory
holds of one (doc/ir.md, section 2.1). so a vector of a loaded i1 is a load of bytes and its zero extension is the
bytes extended, on a target with registers for masks and on one without. what a comparison gives is held as its mask
in place of this (`mirl.opt.vectorise.route.condition_bits`)

### truth

```mach
pub fun truth(x: *Run, v: Value) bool
```

whether a scalar is an i1

### unlaned

```mach
pub fun unlaned(x: *Run, v: Value) opt[str]
```

why value `v`, which an access loads or stores, can be no lane of a vector, none where it can. every form the pass makes
asks this of each value an access moves, so none makes a vector of one that has none

### in_ops

```mach
pub fun in_ops(acc: *Accesses, i: Instruction) bool
```

whether instruction `i` is one of the latch's operations the vector loop carries

### op_of

```mach
pub fun op_of(x: *Run, acc: *Accesses, v: Value) opt[Instruction]
```

the instruction of the latch whose one result a value is, none for any other value

### push

```mach
pub fun push[T](into: *std.collections.vector.Vector[T], t: T) err[mirl.pass.refusal.Error]
```

add an entry to a list

