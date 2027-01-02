[mirl](../README.md) / [ir](README.md) / **form**

# mirl.ir.form

the named forms: operations the ir spells as a pattern of its own opcodes,
with no opcode of their own, which a target may compute as one

a form is a pattern rooted at one instruction: its parts, the root and the
instructions defining what the root reads, as far down as the pattern
goes, and a condition on what they matched. it is read off the root and
the definitions of what it reads, never off what a value holds when the
code runs, so an unoptimised build makes and reads it as an optimised one
does. a form reads its leaves, operands of its parts no part covers, and
its interior is every part but the root.

a form is named in four places, each reading it through `matched`, so it
has one definition: a target states the form it computes packed as a row
keyed by the root's opcode and the form
(`mirl.target.capability.Operation`), a rule of a target's selection
matches it by its parts as nodes, the one its root is naming the form
(`mirl.machine.select.rule.Node`), a pass that makes the form asks for its
row before making it, and an emitter with no rules, as wasm's and spir-v's,
asks `of` of each instruction and emits the form from its leaves where its
table has one.

what a form takes of its parts is a condition on them, so a target that
computes no form computes each part as the opcode it is, which is always
correct. a form adds what a target computes, never what the ir means.

whole:      no form, the root's opcode itself
splat:      a vbuild whose every operand is one value, the first, or a
            constant of the first's value, reading that value
atomic.sub: an atomic.add of a neg, reading the address and the negated
            value
ext.low.u:  an ext.u to lanes twice as wide of a shuffle of one vector with
            itself taking its low half in order, reading that vector, so it
            gives a vector as wide as the one it reads, and ext.low.s the
            same of an ext.s
ext.high.u: an ext.u to lanes twice as wide of a shuffle of one vector with
            itself taking its high half in order, reading that vector, and
            ext.high.s the same of an ext.s
slide:      a shuffle of two vectors of its own lane count taking lanes
            `k` to `k + n - 1` of the two joined, `0 < k < n`, reading the
            two: the vector `k` lanes past the start of the first
shl.known:  a shl of a vector that shifts every lane by one known count
            below the width of a lane, reading the vector and the counts,
            and shr.u.known and shr.s.known the same of a right shift. each
            is a shift by one count too (`wider`)
shl.one:    a shl of a vector that shifts every lane by one count, reading
            the vector and the counts, and shr.u.one and shr.s.one the same
            of a shr.u and a shr.s
join:       a shuffle of two vectors giving every lane of the first and then
            every lane of the second, reading the two
cut:        a shuffle giving some lanes of its first operand, a run of them
            in order past the first, reading that operand
seconds:    a shuffle of two vectors of its own lane count taking the second
            of each pair of lanes of the two joined, in order, reading the
            two: the high halves of lanes twice as wide

Source: [`src/ir/form.mach`](../../../src/ir/form.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Form`](#form) | `def` | a named form, an index of `SHAPES` |
| [`Part`](#part) | `rec` | one instruction of a form's pattern: part 0 is the root, and any other the instruction whose result 0 is operand `operand` of part `parent`, an earlier part |
| [`Leaf`](#leaf) | `rec` | an operand of a part a form reads |
| [`Shape`](#shape) | `rec` | a form's definition |
| [`Matched`](#matched) | `rec` | the instructions of a body a form's parts matched |

| Functions | |
| :--- | :--- |
| [`half`](#half) | the half extension of a vector by `kind`, `ext.u` or `ext.s`, of its high half where `high` and of its low otherwise |
| [`halving`](#halving) | whether a form is a half extension, the form `ext.low.u` and the rest |
| [`high`](#high) | whether a half extension extends the high half |
| [`slid_by`](#slid_by) | the lanes a slide's shuffle moves its first operand down by, `k` of `mirl.ir.form`'s slide, none where the shuffle is no slide: two operands and a result of one lane count `n`, taking lanes `k` to `k + n - 1` of the two joined, `0 < k < n` |
| [`one_shift`](#one_shift) | the form a shift of every lane by one count is, by one known below the lanes' width where `known`, `WHOLE` for any other operation |
| [`known_shift`](#known_shift) | whether a form is a shift by one known count |
| [`wider`](#wider) | the form every instruction of form `f` also is, whose row holds for it where no row states `f`: a shift by one count for one by a known count, and otherwise `WHOLE`, the opcode itself |
| [`root`](#root) | the opcode of a form's root |
| [`name`](#name) | how text and diagnostics spell a form, empty for `WHOLE` |
| [`matched`](#matched-1) | the instructions of a body a form matches at a root, none where the root is not the form |
| [`holds`](#holds) | whether an instruction of a body is a form, every instruction being `WHOLE` |
| [`of`](#of) | the first form an instruction of a body is, `WHOLE` where it is none |
| [`takes`](#takes) | whether a form reads operand `operand` of its root, as a leaf or as a part it computes, every operand for `WHOLE` |
| [`reads`](#reads) | how many leaves a form reads |
| [`leaf`](#leaf-1) | leaf `k` of a form a match of it reads |
| [`sole`](#sole) | whether every interior part of a match stands in the root's block and is read only by its parent, as an operand, so the form computing the root leaves no part to compute apart |
| [`enclosing`](#enclosing) | the match of a form whose interior holds an instruction of a body, every interior part sole (`sole`), none where no such match holds it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WHOLE` | `Form` | `0` |  |
| `SPLAT` | `Form` | `1` |  |
| `ATOMIC_SUB` | `Form` | `2` |  |
| `EXT_LOW_U` | `Form` | `3` |  |
| `EXT_HIGH_U` | `Form` | `4` |  |
| `EXT_LOW_S` | `Form` | `5` |  |
| `EXT_HIGH_S` | `Form` | `6` |  |
| `SLIDE` | `Form` | `7` |  |
| `SHL_KNOWN` | `Form` | `8` |  |
| `SHR_U_KNOWN` | `Form` | `9` |  |
| `SHR_S_KNOWN` | `Form` | `10` |  |
| `SHL_ONE` | `Form` | `11` |  |
| `SHR_U_ONE` | `Form` | `12` |  |
| `SHR_S_ONE` | `Form` | `13` |  |
| `JOIN` | `Form` | `14` |  |
| `CUT` | `Form` | `15` |  |
| `SECONDS` | `Form` | `16` |  |
| `MOST_PARTS` | `u32` | `5` | the most parts and leaves a form has |
| `MOST_LEAVES` | `u32` | `4` |  |
| `SHAPES` | `[17]Shape` | `[17]Shape{...}` |  |

## Types

### Form

```mach
pub def Form: u8
```

a named form, an index of `SHAPES`

### Part

```mach
pub rec Part {
    opcode:  Opcode;
    parent:  u8;
    operand: u8;
}
```

one instruction of a form's pattern: part 0 is the root, and any other the
instruction whose result 0 is operand `operand` of part `parent`, an
earlier part

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | the opcode of the instruction |
| `parent` | `u8` | the part it defines an operand of, ignored for the root |
| `operand` | `u8` | the operand of the parent it defines |

### Leaf

```mach
pub rec Leaf {
    part:    u8;
    operand: u8;
}
```

an operand of a part a form reads

| Field | Type | |
| :--- | :--- | :--- |
| `part` | `u8` | the part |
| `operand` | `u8` | its operand |

### Shape

```mach
pub rec Shape {
    name:   str;
    parts:  [5]Part;
    count:  u32;
    leaves: [4]Leaf;
    reads:  u32;
    holds:  fun(*Module, *Body, *Matched) bool;
}
```

a form's definition

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | how text and diagnostics spell it |
| `parts` | `[5]Part` | its pattern, the first `count` |
| `count` | `u32` | how many parts it has, at least one |
| `leaves` | `[4]Leaf` | what it reads, in the order a target's instruction of it reads them, the first `reads` |
| `reads` | `u32` | how many leaves it reads |
| `holds` | `fun(*Module, *Body, *Matched) bool` | the condition on what the parts matched, beyond their opcodes |

### Matched

```mach
pub rec Matched {
    at:     [5]*InstructionData;
    values: [5]Value;
    count:  u32;
}
```

the instructions of a body a form's parts matched

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[5]*InstructionData` | each part's instruction, the root's first |
| `values` | `[5]Value` | the value each part but the root defines, which its parent reads |
| `count` | `u32` | how many parts matched |

## Functions

### half

```mach
pub fun half(kind: Opcode, high: bool) Form
```

the half extension of a vector by `kind`, `ext.u` or `ext.s`, of its high half where `high` and of its low otherwise

### halving

```mach
pub fun halving(f: Form) bool
```

whether a form is a half extension, the form `ext.low.u` and the rest

### high

```mach
pub fun high(f: Form) bool
```

whether a half extension extends the high half

### slid_by

```mach
pub fun slid_by(m: *Module, b: *Body, d: *InstructionData) opt[u32]
```

the lanes a slide's shuffle moves its first operand down by, `k` of `mirl.ir.form`'s slide, none where the
shuffle is no slide: two operands and a result of one lane count `n`, taking lanes `k` to `k + n - 1` of the two
joined, `0 < k < n`

### one_shift

```mach
pub fun one_shift(code: Opcode, known: bool) Form
```

the form a shift of every lane by one count is, by one known below the lanes' width where `known`, `WHOLE` for any
other operation

### known_shift

```mach
pub fun known_shift(f: Form) bool
```

whether a form is a shift by one known count

### wider

```mach
pub fun wider(f: Form) Form
```

the form every instruction of form `f` also is, whose row holds for it where no row states `f`: a shift by one count
for one by a known count, and otherwise `WHOLE`, the opcode itself

### root

```mach
pub fun root(f: Form) Opcode
```

the opcode of a form's root

### name

```mach
pub fun name(f: Form) str
```

how text and diagnostics spell a form, empty for `WHOLE`

### matched

```mach
pub fun matched(m: *Module, b: *Body, d: *InstructionData, f: Form) opt[Matched]
```

the instructions of a body a form matches at a root, none where the root is not the form. `WHOLE` matches any
instruction as its one part

### holds

```mach
pub fun holds(m: *Module, b: *Body, d: *InstructionData, f: Form) bool
```

whether an instruction of a body is a form, every instruction being `WHOLE`

### of

```mach
pub fun of(m: *Module, b: *Body, d: *InstructionData) Form
```

the first form an instruction of a body is, `WHOLE` where it is none

### takes

```mach
pub fun takes(f: Form, operand: usize) bool
```

whether a form reads operand `operand` of its root, as a leaf or as a part it computes, every operand for `WHOLE`.
one it does not is stated by its condition, as each lane of a splat after the first

### reads

```mach
pub fun reads(f: Form) u32
```

how many leaves a form reads

### leaf

```mach
pub fun leaf(mt: *Matched, f: Form, k: u32) Value
```

leaf `k` of a form a match of it reads

### sole

```mach
pub fun sole(b: *Body, mt: *Matched, f: Form) bool
```

whether every interior part of a match stands in the root's block and is read only by its parent, as an operand,
so the form computing the root leaves no part to compute apart. a part read anywhere else is computed as the
opcode it is, and the root as the opcode it is too

### enclosing

```mach
pub fun enclosing(m: *Module, b: *Body, i: Instruction, f: Form) opt[Matched]
```

the match of a form whose interior holds an instruction of a body, every interior part sole (`sole`), none where
no such match holds it

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body |
| `i` | the instruction |
| `f` | the form |
| **returns** | the match, found by following the one reader of each part up to the root |

