[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **served**

# mirl.machine.select.served

the row check: every operation a unit packs, and every form a target computes on scalars, is served by a rule

a unit's row states an operation packed for every value of its operands
(`mirl.target.capability.Operation`), so selection must cover it whatever
the values are. the check runs once for each basis a function stands on,
the build's when the back end prepares the target and each widened one when
the module's table opens it (`mirl.target.widening`), over every row of
every unit the basis meets whose condition it meets and whose lane types
the unit packs, the rows `mirl.target.vector.native` answers packed. a row
is served when one rule of the table is total, and a row no rule serves
refuses the basis:

total: its root is the row's opcode, or under widened masks a comparison's
sign extension over the comparison, no node needs a constant operand, its
hook is none or one the table states reads only types and the root's
immediates (`rule.Table.shapes`), so its guard reads no value fact, and
shape hooks of one row together serve every count the unit holds, as the
table states and this check does not prove. its type tests admit the
values of the row's packed instance as selection's guard tests them: each
value is a vector of lanes or a scalar as the operation reads or gives it
(`instance`), a test of lanes admits a vector whose lane type its class
holds, any other test a scalar its class holds or a vector where its class
is the vector class, so a scalar rule serves no vector row, and a widened
comparison's extension gives integer lanes as wide as the lanes compared.
a row whose integer lane is wider than the word the target computes at is
instanced as its words form (`opcode.table.words_of`), as the wide
legalisation rewrites it, its lane read or given as scalars of the word.
the build admits every row it emits. a computed source reads the root's
immediates and types alone, never a value. a row is served when a total rule
has room for the most lanes of it the unit holds at every register position
that takes a vector of the instance, read by
`mirl.machine.instruction.vector_room` as selection reads it, so a rule that
reads a vector through a narrower view of its register serves no row
selection would refuse it at. a total rule with room for no lane is never
taken and is no part of the timing verdict.

relatively timed is a verdict kept on the basis (`basis.Lanewise`), and it
refuses nothing. a row is relatively timed for integer lanes under a set of
timing modes when no rule selection can take for it depends on a value of
the match, as selection asks it (`quiet`), or every rule of the
lane-by-lane form does too. selection takes a dependent rule for a secret
only where every rule that matches depends, so the row is shielded where a
total rule that depends on none matches at every lane count. no rule
matches a count past its room, so past the room of every dependent total
rule each of the rules that together serve the row depends on none, whatever
its hook, and up to there one with no hook and as much room matches
(`Shield`). the sets are those
`mirl.ct` reads a constant-time function's code under: a soft function's
under the modes the system states and again under those its set can lift,
a hard function's under the modes the build guarantees. a function takes
the row lane by lane where it is not relatively timed under a set of its
reading, and every other function packs it
(`mirl.target.vector.packed`). a shuffle's rules each take some orders of its
lanes, so its row is lane by lane only where no quiet rule takes any, and the
quiet ones' orders are kept beside the verdict (`basis.Ordered`) for what
makes a shuffle to ask. a unit's holding of vectors of an integer
lane type is judged the same way, the unit's loads and stores of one and
the moves within a vector class against a scalar load and store of the
lane, and a function of a reading under which it is not timed holds no
vector of the lane type on the unit (`mirl.target.vector.split_for`), so
none of its secrets reaches a vector register. so under riscv's zkt
without zvkt, where every vector row depends on data, loads and stores
too, and every scalar row is quiet, soft and hard functions alike hold and
compute such vectors lane by lane. the lane-by-lane form is made of scalar
operations on one lane of the row's width, or of the narrowest width the
target computes above it: the same operation for a lanewise one, from the
lane's type to the type a conversion gives, a reduction's operation, a
comparison and a select for an integer minimum or maximum, and a load and
a store for an operation that moves lanes, which goes through a slot. every
rule of those operations whose type tests admit those types counts,
whatever its hook, as the lane's values choose among them. a test of one
bit admits only a comparison's result or an operand the operation reads as
a condition, as a select's first. a copy a rule emits is timed as the set's
moves within its class, the scalar's for the lane-by-lane form and each
vector class's for a vector rule, as the lowering of copies emits one. a
row's input holds a value
when an operand position its timing depends on reads one, directly or
through a temporary an instruction reading one wrote, or when a flag or a
register an operand names that it reads was written by such an
instruction before it. any other implicit write, as vstart's reset or the
vl a vset sets from immediates, is taken to carry no operand's value, so a
gate that leaves rvv's vl, vtype, vstart and the mask v0, which no rule
writes, leaves no input of the rule. where no rule serves the lane-by-lane
form, the vector rule must depend on no value on its own. float lanes are
exempt, since sema refuses a secret operand to every float operation.

a target's scalar form rows (`mirl.target.capability.Forms`) are checked the
same way, as a pass that would rewrite a form's parts leaves them where the
row says the build computes the form: every row whose condition the basis
meets is served at each width it lists when the rules whose pattern is the
form's parts, no node needing a constant, with no hook or a shape of the
table, whose type tests admit integers of the width, and whose rows the
build admits are together chosen for every ordering the root's opcode
admits, one taking any where it admits none. a row no rule serves refuses
the basis.

the check reads static rows and the basis's context alone, in the order the
rows and rules are stated, so it is deterministic, and it costs the units'
rows times the table's rules times the rows each rule emits.

Source: [`src/machine/select/served.mach`](../../../../src/machine/select/served.mach)

Uses types from [`mirl.target.basis`](../../target/basis.md), [`mirl.target.vector`](../../target/vector.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unserved`](#unserved) | `rec` | a row of a unit no rule serves for every value of its operands |
| [`Unformed`](#unformed) | `rec` | a scalar form row of the target no rule serves at a width it lists |
| [`Error`](#error) | `tag` | why the check refused |

| Functions | |
| :--- | :--- |
| [`judge`](#judge) | judge a basis against its family's table: every row the basis packs must be served by a total rule, and the rows a constant-time function takes lane by lane, as no total rule is timed relative to the lanes under the modes its code is read under, are kept on the basis |

---

## Types

### Unserved

```mach
pub rec Unserved {
    unit:      u32;
    row:       u32;
    operation: Operation;
}
```

a row of a unit no rule serves for every value of its operands

| Field | Type | |
| :--- | :--- | :--- |
| `unit` | `u32` | the unit's place among the target's units |
| `row` | `u32` | the row's place among the unit's operations |
| `operation` | `Operation` | the row |

### Unformed

```mach
pub rec Unformed {
    row:   u32;
    form:  Form;
    width: u32;
}
```

a scalar form row of the target no rule serves at a width it lists

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `u32` | the row's place among the target's form rows |
| `form` | `Form` | its form |
| `width` | `u32` | the width |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    uncarried;
    unit:     mirl.target.vector.Error;
    hold:     mirl.target.basis.Error;
    unserved: Unserved;
    unformed: Unformed;
}
```

why the check refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `uncarried` |  | the family carries no record of the basis's instruction set |
| `unit` | `mirl.target.vector.Error` | a unit's condition or rows could not be read |
| `hold` | `mirl.target.basis.Error` | the condition of a row of the table's holds could not be read |
| `unserved` | `Unserved` | a row no rule serves |
| `unformed` | `Unformed` | a scalar form row no rule serves |

## Functions

### judge

```mach
pub fun judge(a: *std.allocator.Allocator, isas: *Isas, b: *Basis) err[Error]
```

judge a basis against its family's table: every row the basis packs must be
served by a total rule, and the rows a constant-time function takes lane by
lane, as no total rule is timed relative to the lanes under the modes its
code is read under, are kept on the basis

| Parameter | |
| :--- | :--- |
| `a` | the allocator the timing contexts and the verdict take |
| `isas` | the records of the sets the family carries |
| `b` | the basis, whose `lanewise` and `ordered` it fills |
| **returns** | nothing, or the first row no rule serves, or why a row or unit could not be read |

