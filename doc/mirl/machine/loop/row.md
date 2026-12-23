[mirl](../../README.md) / [machine](../README.md) / [loop](README.md) / **row**

# mirl.machine.loop.row

a target's loop: a pseudo-instruction stated as data, expanded into the
rows of masc's catalog once allocation has placed its operands

an operation no instruction does on its own, and no straight-line
expansion can do, as a read-modify-write made of a load-reserved and
store-conditional pair, is selected to a loop that names its operands and
scratch registers. its steps come in three parts: the ones before its body,
the body, which branches back to its own start, and the ones after it. the
expansion places the body in a block of its own, so no spill, reload or
other instruction lands inside it, and its jump ends the block before the
body and the body. a part is a list of step lists, so loops share the
steps they have in common, and a loop takes parameters, immediates its
steps' formulas read, so one loop serves every width of a narrow field.

a loop writes before it has finished reading, since its body runs again
after it writes, so a location it writes is none it reads. an implicit
register or flag a step reads is one an earlier step writes, so the loop
reads nothing implicitly that is live into it, and only its implicit
writes are seen outside it.

every loop names the constraint its body keeps, which its set states: a
load-reserved and store-conditional pair, a compare and swap, or neither.

Source: [`src/machine/loop/row.mach`](../../../../src/machine/loop/row.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Term`](#term) | `rec` | one parameter of a loop scaled |
| [`Formula`](#formula) | `rec` | an immediate computed from a loop's parameters: its two terms summed and the offset added, as the shift that takes a field of the parameter width to the top of a register of the parameter register width |
| [`Source`](#source) | `tag` | where an operand of a step comes from |
| [`Sources`](#sources) | `rec` | sources as a pointer to static sources and a count |
| [`Step`](#step) | `rec` | one instruction of a loop |
| [`Steps`](#steps) | `rec` | steps as a pointer to static steps and a count |
| [`Parts`](#parts) | `rec` | the step lists a part of a loop runs in order, so loops share the lists they have in common, such as the steps that find a narrow field in its word |
| [`Roles`](#roles) | `rec` | the roles of a loop's operand positions as a pointer to static roles and a count |
| [`Kind`](#kind) | `tag` | what a body is built around |
| [`Constraint`](#constraint) | `rec` | the shape a body keeps, stated by the set for each kind of loop it writes |
| [`Loop`](#loop) | `rec` | one loop |
| [`Loops`](#loops) | `rec` | a set's loops as a pointer to static loop pointers and a count |
| [`Breach`](#breach) | `tag` | how a body breaks its constraint, by the step of the body it names |

| Functions | |
| :--- | :--- |
| [`steps_in`](#steps_in) | how many steps a part has |
| [`step_of`](#step_of) | a part's k-th step, below `steps_in` |
| [`loops`](#loops-1) | whether a loop has a body, which a straight sequence has not |
| [`count`](#count) | how many steps a loop has, the jump counted once, and not at all with no body |
| [`step`](#step-1) | a loop's step in program order: before, the jump, the body and after, with no jump when it has no body |
| [`evaluate`](#evaluate) | the immediate a formula gives of the parameters its two terms name |
| [`check`](#check) | whether a loop keeps the schema |
| [`constrained`](#constrained) | whether a loop's body keeps its constraint, a straight sequence always keeping it |
| [`carries`](#carries) | whether a set's loops hold a loop |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SEQUENCE` | `Constraint` | `Constraint{...}` | the constraint of a straight sequence, which has no body to constrain |
| `NONE` | `Loops` | `Loops{...}` | the loops of a set that states none |
| `NO_PARTS` | `Parts` | `Parts{...}` | a part with no step |
| `ROLE` | `str` | `"position that both reads and writes"` |  |
| `PARAMETER` | `str` | `"formula naming a position that is no parameter, or an operand source naming a parameter"` |  |
| `OPERAND` | `str` | `"source naming an operand past the loop's positions"` |  |
| `ARITY` | `str` | `"step with another count of sources than its row has positions"` |  |
| `JUMP` | `str` | `"jump that names its target other than once, or names the body or the block after it"` |  |
| `TARGET` | `str` | `"step other than the jump naming the jump's target"` |  |
| `BACK` | `str` | `"body with no step naming its start"` |  |
| `STRAIGHT` | `str` | `"loop with no body naming the body or the block after it"` |  |
| `IMPLICIT` | `str` | `"step reading an implicit register or flag no earlier step writes"` |  |

## Types

### Term

```mach
pub rec Term {
    parameter: u8;
    scale:     i64;
}
```

one parameter of a loop scaled

| Field | Type | |
| :--- | :--- | :--- |
| `parameter` | `u8` | the loop's operand position the parameter stands at |
| `scale` | `i64` | what it is multiplied by |

### Formula

```mach
pub rec Formula {
    terms:  [2]Term;
    offset: i64;
}
```

an immediate computed from a loop's parameters: its two terms summed and
the offset added, as the shift that takes a field of the parameter width to
the top of a register of the parameter register width

| Field | Type | |
| :--- | :--- | :--- |
| `terms` | `[2]Term` | the scaled parameters, a scale of 0 leaving one out |
| `offset` | `i64` | the constant added |

### Source

```mach
pub tag Source: u8 {
    operand: u8;
    literal: i64;
    formula: Formula;
    fixed:   masc.core.register.Id;
    head;
    exit;
    target;
    address: u8;
}
```

where an operand of a step comes from

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `u8` | the loop's operand at this position, a register |
| `literal` | `i64` | a fixed immediate, enumerant or condition |
| `formula` | `Formula` | an immediate computed from the loop's parameters |
| `fixed` | `masc.core.register.Id` | a register masc's file names, such as a hardwired zero |
| `head` |  | the body, which a branch back to its start runs again |
| `exit` |  | the block after the body, which a branch out of it leaves to |
| `target` |  | the block the loop's jump goes to, in the jump alone |
| `address` | `u8` | memory at the address the loop's operand at this position holds, a register, as x86's cmpxchg names its destination |

### Sources

```mach
pub rec Sources {
    at:  *Source;
    len: u32;
}
```

sources as a pointer to static sources and a count

### Step

```mach
pub rec Step {
    row:      *masc.core.row.Row;
    operands: Sources;
}
```

one instruction of a loop

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | a row of masc's catalog for the target, by the handle masc publishes for it |
| `operands` | `Sources` | one source per operand position of the row, in order |

### Steps

```mach
pub rec Steps {
    at:  *Step;
    len: u32;
}
```

steps as a pointer to static steps and a count

### Parts

```mach
pub rec Parts {
    at:  *Steps;
    len: u32;
}
```

the step lists a part of a loop runs in order, so loops share the lists
they have in common, such as the steps that find a narrow field in its word

### Roles

```mach
pub rec Roles {
    at:  *masc.core.operand.Role;
    len: u32;
}
```

the roles of a loop's operand positions as a pointer to static roles and a count

### Kind

```mach
pub tag Kind: u8 {
    llsc;
    cas;
    plain;
}
```

what a body is built around

| Case | Payload | |
| :--- | :--- | :--- |
| `llsc` |  | a load-reserved and store-conditional pair, as RISC-V's lr and sc and AArch64's exclusive pair, whose eventual success the core guarantees only to a body of the constrained shape |
| `cas` |  | one compare and swap, an access that reads and writes memory in one row, as x86's cmpxchg, AArch64's LSE cas and RISC-V's Zacas amocas, retried while the value it found is not the one it expected. no guarantee of the core is needed, as the swap fails only when another store succeeded |
| `plain` |  | neither, a body the core guarantees nothing of, held to its limit alone, and every straight sequence, which has no body |

### Constraint

```mach
pub rec Constraint {
    kind:   Kind;
    limit:  u32;
    plain:  masc.core.requirement.Ids;
    atomic: masc.core.requirement.Ids;
}
```

the shape a body keeps, stated by the set for each kind of loop it writes

under llsc the body opens with the load of the pair, holds one store of
the pair, and between and around them only rows that need no more than the
plain extensions, touch no memory, serialise nothing and transfer control
only by a conditional branch, the one back to its start after the store.
under cas the body holds one access, a row that reads and writes memory
through the atomic extensions, and around it only such plain rows, the
branch back to its start after the swap. under plain the body is held to
its limit alone. a row is admitted by a list of atoms, extensions and state
values, when it requires none or every atom one of its alternatives
requires held is in the list.

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what the body is built around |
| `limit` | `u32` | the most instructions a body holds, its jump out counted |
| `plain` | `masc.core.requirement.Ids` | the atoms a step of a body other than its atomic access may require |
| `atomic` | `masc.core.requirement.Ids` | the atoms the reserved pair or the compare and swap requires, so a plain load or store is neither |

### Loop

```mach
pub rec Loop {
    name:       str;
    constraint: *Constraint;
    roles:      Roles;
    before:     Parts;
    body:       Parts;
    after:      Parts;
    jump:       Step;
}
```

one loop

a loop with no body is a straight sequence of steps, expanded in place, for
an operation that one instruction does once its operands are prepared, such
as one on a narrow field that shares the steps of the loops on it.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the spelling the text form prints, unique among the target's loops |
| `constraint` | `*Constraint` | the shape its body keeps, one its set states |
| `roles` | `Roles` | each operand position's role: a register the loop reads, one it writes, never both, or none for a parameter, an immediate that formulas read, such as the width of a field |
| `before` | `Parts` | the steps before the body, which end the block the loop stands in |
| `body` | `Parts` | the steps of the body, a block of their own that branches back to its start, none for a straight sequence |
| `after` | `Parts` | the steps after the body, which open the block after it |
| `jump` | `Step` | an unconditional jump, its target the block it goes to, which ends the block before the body and the body, unused with no body |

### Loops

```mach
pub rec Loops {
    at:  **Loop;
    len: u32;
}
```

a set's loops as a pointer to static loop pointers and a count

### Breach

```mach
pub tag Breach: u8 {
    long: u32;
    opened;
    access: u32;
    stored;
    row:    u32;
    branch: u32;
    retry:  u32;
}
```

how a body breaks its constraint, by the step of the body it names

| Case | Payload | |
| :--- | :--- | :--- |
| `long` | `u32` | it holds this many instructions, its jump counted, past the limit |
| `opened` |  | under llsc it does not open with the load of the reserved pair, a step that only reads memory through a row requiring the atomic extensions |
| `access` | `u32` | a step touches memory other than as its kind's atomic access, or a second store or swap |
| `stored` |  | it holds no store of the pair under llsc, a step that only writes memory through a row requiring the atomic extensions, or no swap under cas, a step that reads and writes memory through one |
| `row` | `u32` | a step needs an extension past the plain ones, or serialises, as a fence or a system instruction does |
| `branch` | `u32` | a step transfers control other than by a conditional branch |
| `retry` | `u32` | a branch back to the body's start before the store or the swap, or a second |

## Functions

### steps_in

```mach
pub fun steps_in(p: Parts) u32
```

how many steps a part has

### step_of

```mach
pub fun step_of(p: Parts, k: u32) *Step
```

a part's k-th step, below `steps_in`

### loops

```mach
pub fun loops(l: *Loop) bool
```

whether a loop has a body, which a straight sequence has not

### count

```mach
pub fun count(l: *Loop) u32
```

how many steps a loop has, the jump counted once, and not at all with no body

### step

```mach
pub fun step(l: *Loop, k: u32) *Step
```

a loop's step in program order: before, the jump, the body and after, with
no jump when it has no body

### evaluate

```mach
pub fun evaluate(f: Formula, first: i64, second: i64) i64
```

the immediate a formula gives of the parameters its two terms name

| Parameter | |
| :--- | :--- |
| `f` | the formula |
| `first` | the parameter its first term names |
| `second` | the parameter its second term names |

### check

```mach
pub fun check(l: *Loop, file: *masc.core.register.File) opt[str]
```

whether a loop keeps the schema

| Parameter | |
| :--- | :--- |
| `l` | the loop |
| `file` | the register file its rows name registers of, which tells a fixed register a step writes from the implicit ones a later step reads |
| **returns** | none, or what it breaks |

### constrained

```mach
pub fun constrained(l: *Loop) opt[Breach]
```

whether a loop's body keeps its constraint, a straight sequence always
keeping it

| Parameter | |
| :--- | :--- |
| `l` | the loop |
| **returns** | none, or the first way the body breaks it |

### carries

```mach
pub fun carries(loops: *Loops, l: *Loop) bool
```

whether a set's loops hold a loop

