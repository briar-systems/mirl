[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **pattern**

# mirl.machine.select.engine.pattern

matching a rule's pattern to the instructions of a block

a pattern is a tree of nodes over a root. a match binds each node to an instruction, and the questions here are what
choosing the rule would cover: whether the tree fits (`matches`), whether every node after the root is read by the
match alone (`consumes`), which values it writes back, and what secrets it touches or would leak.

Source: [`src/machine/select/engine/pattern.mach`](../../../../../src/machine/select/engine/pattern.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md), [`mirl.machine.select.candidates`](../candidates.md), [`mirl.machine.select.rule`](../rule.md).

| Functions | |
| :--- | :--- |
| [`reading`](#reading) | whether an instruction only reads memory: its row reads memory and writes none, states no ordering and it is not volatile, so one such may move past another, as their order changes no value either reads |
| [`fuses_declassify`](#fuses_declassify) | whether match `mt` of rule `r` covers a declassify anywhere but at its root or as the condition a conditional branch at its root reads, so it would fuse a declassified value with one that is not, which no row of any table may: such a rule never matches, so emission's points name only what a declassify leaves |
| [`carries_point`](#carries_point) | whether emit `e` of rule `r`'s expansion for match `mt`, which covers a declassify, is the instruction its point stands on: under a conditional branch at the root, each conditional branch it emits, which reads the condition, and for a declassify at the root, the last it emits, which leaves the declassified value |
| [`covers_fixed`](#covers_fixed) | whether a match covers an access no later step may move or merge: a volatile one, or an atomic one, which the row of a plain access may make and whose order with another access of its place the row alone does not show |
| [`covers_declassify`](#covers_declassify) | whether a match's root or a node it covers declassifies, so what it emits does: a copy that secrecy ends at, or a branch on a public condition, which emission makes a declassify point of |
| [`access_node`](#access_node) | the node of a match that states the secrecy of the memory its expansion reads or writes: the one node it covers that accesses memory, when that node states its access (`opcode_row.states_access`), what it writes (`opcode_row.states_write`) or what it copies (`opcode_row.states_copy`), as the load an extending load's root covers |
| [`framed_slot`](#framed_slot) | the frame extent the ir instruction `x` states, its slot the frame slot made for the alloca its address is formed from, none where it states none |
| [`result_at`](#result_at) | the value a match binds a slot to, none where it binds none |
| [`matches`](#matches) | whether every node of a rule matches, its operands swapped as `swapped` says |
| [`only_use`](#only_use) | whether every use of a value is by instruction `by`, which may read it at more than one operand |
| [`consumes`](#consumes) | which nodes a match consumes, none when it covers what it may not |
| [`written_of`](#written_of) | the write back of node `node` an expansion of a rule makes, none where it makes none |
| [`retract`](#retract) | take back the choice of `x`, a node after the root a match writes back, which the match's root defines in its place |
| [`unmatched_of`](#unmatched_of) | the refusal of an instruction no rule takes, with the types it is over |
| [`shape`](#shape) | what defines operand `k` of an instruction, as the rules' lists split them: a constant or an instruction of its block, any other reads as no rule's shape |
| [`touches_secret`](#touches_secret) | whether a match reads or makes a secret |
| [`leaks`](#leaks) | whether a rule that holds of a match would put a secret, or a value the walk of the code cannot tell is none, in a row whose timing depends on it, which the timing check or that walk would refuse (`mirl.machine.timing`, `mirl.ct`) |
| [`key_atom`](#key_atom) | the atom of the key of a split an instruction reads, NONE where the split has none, the instruction lacks it, or a paired key's two operands differ |
| [`leaf_count`](#leaf_count) | count, or with `add` false uncount, the reads of `leaf_reads` |
| [`unmatched_match`](#unmatched_match) | a match of no rule over the function, which an inline assembly item's choice holds |
| [`inside`](#inside) | where in a stack slot an address points: an alloca's result is its slot's first byte, and an address a constant number of bytes past such an address is that many further in |
| [`moved_type`](#moved_type) | the type a load reads or a store writes |
| [`in_place`](#in_place) | whether a load or a store reads or writes bytes of a stack slot in place: one neither volatile nor kept, whose address is inside a slot by `inside` and whose value lies whole within the slot, held in a class the frame code moves to and from memory at exactly the value's bytes |

---

## Functions

### reading

```mach
pub fun reading(d: *InstructionData) bool
```

whether an instruction only reads memory: its row reads memory and writes none, states no ordering and it is not
volatile, so one such may move past another, as their order changes no value either reads. which of two faults is
met first is no value the program reads

### fuses_declassify

```mach
pub fun fuses_declassify(st: *State, r: *Rule, mt: *Match) bool
```

whether match `mt` of rule `r` covers a declassify anywhere but at its root or as the condition a conditional branch
at its root reads, so it would fuse a declassified value with one that is not, which no row of any table may: such a
rule never matches, so emission's points name only what a declassify leaves

### carries_point

```mach
pub fun carries_point(st: *State, r: *Rule, mt: *Match, e: u32) bool
```

whether emit `e` of rule `r`'s expansion for match `mt`, which covers a declassify, is the instruction its point
stands on: under a conditional branch at the root, each conditional branch it emits, which reads the condition, and
for a declassify at the root, the last it emits, which leaves the declassified value. no other emit of the expansion
holds that value, so none other is marked

### covers_fixed

```mach
pub fun covers_fixed(st: *State, mt: *Match) bool
```

whether a match covers an access no later step may move or merge: a volatile one, or an atomic one, which the row
of a plain access may make and whose order with another access of its place the row alone does not show

### covers_declassify

```mach
pub fun covers_declassify(st: *State, mt: *Match) bool
```

whether a match's root or a node it covers declassifies, so what it emits does: a copy that secrecy ends at, or a
branch on a public condition, which emission makes a declassify point of

### access_node

```mach
pub fun access_node(st: *State, mt: *Match) opt[u32]
```

the node of a match that states the secrecy of the memory its expansion reads or writes: the one node it covers that
accesses memory, when that node states its access (`opcode_row.states_access`), what it writes
(`opcode_row.states_write`) or what it copies (`opcode_row.states_copy`), as the load an extending load's root covers. none when no node accesses memory, or more
than one does, or the one that does states nothing

### framed_slot

```mach
pub fun framed_slot(st: *State, x: mirl.ir.id.Instruction) res[Extent, *Error]
```

the frame extent the ir instruction `x` states, its slot the frame slot made for the alloca its address is formed
from, none where it states none

### result_at

```mach
pub fun result_at(mt: *Match, s: Slot) opt[mirl.ir.id.Value]
```

the value a match binds a slot to, none where it binds none

### matches

```mach
pub fun matches(st: *State, r: *Rule, root: mirl.ir.id.Instruction, home: mirl.ir.id.Block, held: u32, swapped: u32, mt: *Match) bool
```

whether every node of a rule matches, its operands swapped as `swapped` says

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `r` | the rule |
| `root` | the instruction, placed in `home` |
| `home` | the block it is in |
| `held` | its `constants_of` |
| `swapped` | the nodes whose first two operands are taken the other way round, the commuting ones tried and the ones the pattern states exchanged |
| `mt` | the match it fills |

### only_use

```mach
pub fun only_use(st: *State, v: mirl.ir.id.Value, by: mirl.ir.id.Instruction) bool
```

whether every use of a value is by instruction `by`, which may read it at more than one operand

### consumes

```mach
pub fun consumes(st: *State, r: *Rule, mt: *Match) opt[u32]
```

which nodes a match consumes, none when it covers what it may not

a node is consumed when its parent is and the parent is the only use of its
results, reading them only at operands the pattern covers and passing none
as an argument of its edges, whose parallel copies read it in a register, and the root counts as consumed unless a later pattern shares it. one that is not consumed is selected again for its other uses, so
it must neither trap nor touch memory, and a consumed one that does may
move to its root only past instructions that do neither, or one that only
reads memory past instructions that do neither or only read (`reading`).

### written_of

```mach
pub fun written_of(r: *Rule, node: u8) opt[mirl.machine.select.rule.Written]
```

the write back of node `node` an expansion of a rule makes, none where it makes none

### retract

```mach
pub fun retract(st: *State, x: mirl.ir.id.Instruction)
```

take back the choice of `x`, a node after the root a match writes back, which the match's root defines in its place

### unmatched_of

```mach
pub fun unmatched_of(st: *State, i: mirl.ir.id.Instruction, op: Operation) Unmatched
```

the refusal of an instruction no rule takes, with the types it is over

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `i` | the instruction |
| `op` | the operation it is refused as |
| **returns** | the refusal's record |

### shape

```mach
pub fun shape(st: *State, d: *InstructionData, k: usize) u32
```

what defines operand `k` of an instruction, as the rules' lists split them: a
constant or an instruction of its block, any other reads as no rule's shape

### touches_secret

```mach
pub fun touches_secret(st: *State, mt: *Match) bool
```

whether a match reads or makes a secret

### leaks

```mach
pub fun leaks(st: *State, r: *Rule, mt: *Match) bool
```

whether a rule that holds of a match would put a secret, or a value the walk
of the code cannot tell is none, in a row whose timing depends on it, which
the timing check or that walk would refuse (`mirl.machine.timing`, `mirl.ct`). a
match that declassifies reads what it covers as public, so it never leaks: a
rule that gave way there would leave the branch on a guard's condition to one
that no longer covers its declassify

### key_atom

```mach
pub fun key_atom(st: *State, d: *InstructionData, s: *mirl.machine.select.candidates.Split) u32
```

the atom of the key of a split an instruction reads, NONE where the split has
none, the instruction lacks it, or a paired key's two operands differ

### leaf_count

```mach
pub fun leaf_count(st: *State, c: *Choice, n: u32, add: bool)
```

count, or with `add` false uncount, the reads of `leaf_reads`. an operand the node's form does not read
(`mirl.ir.form.takes`) is none

### unmatched_match

```mach
pub fun unmatched_match(st: *State) Match
```

a match of no rule over the function, which an inline assembly item's choice holds

### inside

```mach
pub fun inside(st: *State, v: mirl.ir.id.Value) opt[Inside]
```

where in a stack slot an address points: an alloca's result is its slot's first byte, and
an address a constant number of bytes past such an address is that many further in. none
for any other address

### moved_type

```mach
pub fun moved_type(st: *State, d: *InstructionData) Type
```

the type a load reads or a store writes

### in_place

```mach
pub fun in_place(st: *State, at: mirl.ir.id.Instruction) bool
```

whether a load or a store reads or writes bytes of a stack slot in place: one neither
volatile nor kept, whose address is inside a slot by `inside` and whose value lies whole
within the slot, held in a class the frame code moves to and from memory at exactly the
value's bytes. such a load is a reload of those bytes and such a store a spill to them,
as a spilled register's are, so no register holds the address for it. a value of a class
the frame code moves only whole, as risc-v's vector registers, which hold a value shorter
than the vector length, is loaded or stored by its own rule through the slot's address.
worked out once for each instruction

