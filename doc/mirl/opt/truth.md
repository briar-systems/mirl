[mirl](../README.md) / [opt](README.md) / **truth**

# mirl.opt.truth

truths: the i1 an integer holds as its widening, read one way by every pass that makes or reads a select of them

a truth is an i1. a zero extension of one is 0 or 1 and a sign extension 0 or all ones, and a constant of either
form is the truth it holds, a zero being false whichever widening reads it. a condition tests the truth `b` where it
is `b` itself, `ext(b) != 0` or `ext(b) == true`, `ext` either widening and `true` what it gives.

a select on a condition `c` whose arms are truths widened alike computes logic of them, widened as its arms are:
`c ? d : false` is `c & d`, `c ? true : d` is `c | d`, `c ? true : false` is `c` and `c ? false : true` is `c ^ 1`.
an arm that is the truth the condition tests, widened, is the truth of its side: true on the arm taken where the
condition holds and false on the other, so `c ? x : ext(c)` reads its second arm as false. this is what a branch
on `a` whose arms pass a join `ext(b)` and `ext(a)`, the `&&` of a front end, gives once it is a select, and what
its `||` gives with the arms the other way round.

a pass that runs only ahead of the narrow integer legalisation, as if-conversion does, makes the logic of truths
wherever it reads it, since that legalisation widens what the target does not select on single bits. one that also
runs after it, as algebraic simplification does, makes only what the target selects as it stands (`served`).

the forms are read only through instructions open to a rewrite: placed, neither kept nor volatile, and not marked
secret in a function that requires constant time. a logic operation of truths adds no branch and no memory access
and reads only what the select read, so a pass that makes one in place of a select keeps constant time as the
select did.

the negation of a truth that is a comparison open to a rewrite is the comparison that answers the opposite for every
two operands (`mirl.fold.table.complement`), where one has an opcode, so `c ? false : true` of a comparison and a
widened comparison tested against false are one comparison, as a front end gives for `a != b` itself, and select no
exclusive or. a float ordering's complement holds for a nan where it does not, and is no opcode, so its negation
stays `c ^ 1`.

Source: [`src/opt/truth.mach`](../../../src/opt/truth.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Reads`](#reads) | `tag` | what a value reads as a truth |
| [`Truth`](#truth) | `rec` | an arm of a select read as a truth, and how the truth is widened to the select's type |
| [`Logic`](#logic) | `rec` | the logic a select of truths computes |
| [`Negation`](#negation) | `rec` | the comparison that answers the opposite of truth `v` |
| [`Read`](#read) | `rec` | a select of truths read |

| Functions | |
| :--- | :--- |
| [`served`](#served) | whether the target selects the logic `code` of truths as it stands, so a pass may make it after the narrow integer legalisation (`mirl.legal.narrow`) has run, which widens it everywhere else: the condition as it stands always, and an and, an or or an exclusive or where the target states it of single bits |
| [`open`](#open) | whether an instruction is one a rewrite may read through |
| [`width`](#width) | the width of a value's type where it is a scalar integer, an i1 among them, none for any other |
| [`is_truth`](#is_truth) | whether a value is an i1 |
| [`mask_of`](#mask_of) | the low `bits` bits of a word, `bits` at most 64 |
| [`widening`](#widening) | the instruction `v` is the one result of where it is a widening of a truth open to a rewrite, none for any other |
| [`step`](#step) | how value `v` steps one from value `from`: ADD where it is `from + 1` and SUB where it is `from - 1`, the result of a sum with a constant open to a rewrite, none for any other |
| [`true_of`](#true_of) | what widening `code` of a truth of `bits` gives for true, none where it is past a word |
| [`negation`](#negation-1) | the negation of truth `v` as a comparison, where `v` is the result of a comparison open to a rewrite whose complement has an opcode, none for any other truth |
| [`negate`](#negate) | make the negation of truth `v` at the site: its complement where it is a comparison that has one (`negation`), and `v ^ 1` otherwise |
| [`tested`](#tested) | the truth condition `c` tests: `b` where it is `ext(b) != 0` or `ext(b) == true`, and `c` itself otherwise |
| [`of`](#of) | what arm `v` of a select of `bits` on condition `c`, which tests the truth `root`, reads as a truth, `taken` where it is the arm taken when `c` holds |
| [`logic`](#logic-1) | the logic a select of arms `t` and `e` computes, none where they are no truths widened alike or compute none |
| [`read`](#read-1) | the arms of a select on `c` of `then` and `other` read as truths, and the logic they compute, none where it is no select of scalar integers on an i1 |
| [`select`](#select) | make a select on `c` of `then` and `other` at the site, as the logic it computes where its arms are truths and as a select otherwise, answering the value |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ANY` | `Opcode` | `0xffff_ffff` | the widening of a zero, which either extension gives |
| `PLAIN` | `Opcode` | `0xffff_fffe` | the widening of a truth that is an i1 as it stands |
| `NONE` | `Opcode` | `0xffff_ffff` | the opcode of a logic that is the condition as it stands |

## Types

### Reads

```mach
pub tag Reads: u8 {
    other;
    no;
    yes;
    holds: Value;
}
```

what a value reads as a truth

| Case | Payload | |
| :--- | :--- | :--- |
| `other` |  | none this module reads |
| `no` |  | false |
| `yes` |  | true |
| `holds` | `Value` | the truth of this i1 |

### Truth

```mach
pub rec Truth {
    reads: Reads;
    widen: Opcode;
    own:   bool;
}
```

an arm of a select read as a truth, and how the truth is widened to the select's type

| Field | Type | |
| :--- | :--- | :--- |
| `reads` | `Reads` | the truth |
| `widen` | `Opcode` | EXT_U or EXT_S, ANY for a zero either gives, and PLAIN for an arm of an i1 select |
| `own` | `bool` | the arm is the truth its select's condition tests, as it stands or widened, so its side decides it |

### Logic

```mach
pub rec Logic {
    opcode:  Opcode;
    operand: Value;
    widen:   Opcode;
}
```

the logic a select of truths computes

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | AND or OR of the condition and `operand`, XOR of the condition and the true i1, or NONE for the condition as it stands |
| `operand` | `Value` | the other truth of an and or an or |
| `widen` | `Opcode` | EXT_U or EXT_S to the select's type, PLAIN for a select of i1 |

### Negation

```mach
pub rec Negation {
    opcode: Opcode;
    left:   Value;
    right:  Value;
}
```

the comparison that answers the opposite of truth `v`

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | its opcode |
| `left` | `Value` | its first operand |
| `right` | `Value` | its second |

### Read

```mach
pub rec Read {
    then:  Truth;
    other: Truth;
    logic: opt[Logic];
    bits:  u32;
}
```

a select of truths read

| Field | Type | |
| :--- | :--- | :--- |
| `then` | `Truth` | its first arm, the one taken where the condition holds |
| `other` | `Truth` | its second arm |
| `logic` | `opt[Logic]` | the logic the two compute, none where they compute none |
| `bits` | `u32` | the width of its type |

## Functions

### served

```mach
pub fun served(caps: *Capabilities, code: Opcode) bool
```

whether the target selects the logic `code` of truths as it stands, so a pass may make it after the narrow integer
legalisation (`mirl.legal.narrow`) has run, which widens it everywhere else: the condition as it stands always, and
an and, an or or an exclusive or where the target states it of single bits

### open

```mach
pub fun open(m: *Module, f: Function, d: *InstructionData) bool
```

whether an instruction is one a rewrite may read through

### width

```mach
pub fun width(m: *Module, b: *Body, v: Value) res[opt[u32], mirl.pass.refusal.Error]
```

the width of a value's type where it is a scalar integer, an i1 among them, none for any other

### is_truth

```mach
pub fun is_truth(m: *Module, b: *Body, v: Value) res[bool, mirl.pass.refusal.Error]
```

whether a value is an i1

### mask_of

```mach
pub fun mask_of(bits: u32) u64
```

the low `bits` bits of a word, `bits` at most 64

### widening

```mach
pub fun widening(m: *Module, f: Function, b: *Body, v: Value) res[opt[*InstructionData], mirl.pass.refusal.Error]
```

the instruction `v` is the one result of where it is a widening of a truth open to a rewrite, none for any other

### step

```mach
pub fun step(m: *Module, f: Function, b: *Body, v: Value, from: Value) res[opt[Opcode], mirl.pass.refusal.Error]
```

how value `v` steps one from value `from`: ADD where it is `from + 1` and SUB where it is `from - 1`, the result of a
sum with a constant open to a rewrite, none for any other. a truth steps from none, as no extension widens the i1 of
a condition to it

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `b` | its body |
| `v` | the value that may step |
| `from` | the value it may step from |
| **returns** | ADD, SUB or none, or why the sum could not be read |

### true_of

```mach
pub fun true_of(code: Opcode, bits: u32) opt[u64]
```

what widening `code` of a truth of `bits` gives for true, none where it is past a word

### negation

```mach
pub fun negation(m: *Module, f: Function, b: *Body, v: Value) opt[Negation]
```

the negation of truth `v` as a comparison, where `v` is the result of a comparison open to a rewrite whose
complement has an opcode, none for any other truth

### negate

```mach
pub fun negate(s: *Site, v: Value) res[Value, mirl.pass.refusal.Error]
```

make the negation of truth `v` at the site: its complement where it is a comparison that has one (`negation`), and
`v ^ 1` otherwise

### tested

```mach
pub fun tested(m: *Module, f: Function, b: *Body, c: Value) res[Value, mirl.pass.refusal.Error]
```

the truth condition `c` tests: `b` where it is `ext(b) != 0` or `ext(b) == true`, and `c` itself otherwise

### of

```mach
pub fun of(m: *Module, f: Function, b: *Body, v: Value, c: Value, root: Value, taken: bool, bits: u32) res[Truth, mirl.pass.refusal.Error]
```

what arm `v` of a select of `bits` on condition `c`, which tests the truth `root`, reads as a truth, `taken` where it
is the arm taken when `c` holds

### logic

```mach
pub fun logic(t: Truth, e: Truth) opt[Logic]
```

the logic a select of arms `t` and `e` computes, none where they are no truths widened alike or compute none

### read

```mach
pub fun read(m: *Module, f: Function, b: *Body, c: Value, then: Value, other: Value) res[opt[Read], mirl.pass.refusal.Error]
```

the arms of a select on `c` of `then` and `other` read as truths, and the logic they compute, none where it is no
select of scalar integers on an i1

### select

```mach
pub fun select(s: *Site, c: Value, then: Value, other: Value) res[Value, mirl.pass.refusal.Error]
```

make a select on `c` of `then` and `other` at the site, as the logic it computes where its arms are truths and as a
select otherwise, answering the value

