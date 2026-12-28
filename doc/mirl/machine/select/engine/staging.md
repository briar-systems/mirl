[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **staging**

# mirl.machine.select.engine.staging

judging the instructions of an expansion before they are made: which hold a secret, how many bits of a temporary
they read, and which has an encoding that ties no operand

Source: [`src/machine/select/engine/staging.mach`](../../../../../src/machine/select/engine/staging.mach)

Uses types from [`mirl.machine.instruction`](../../instruction.md).

| Functions | |
| :--- | :--- |
| [`fresh_secret`](#fresh_secret) | whether every register a rule's expansion makes of its own may hold a secret, but for those the instructions made prove public after (`publish`): a result of the instruction it is rooted at may be, or its secret mark states its results |
| [`publish`](#publish) | state public each register of `fresh` that an expansion's instructions prove holds no secret: every instruction writing it derives it from immediates, symbols, fixed globals and other registers proved so alone (`formed.derived`), as the indices of a shuffle loaded from read-only data |
| [`moves_secret`](#moves_secret) | whether the memory a rule's expansion reads holds what its root's secret mark states: the root gives no results, so the mark states its memory, and its row reads memory, as a copy's source |
| [`accesses`](#accesses) | whether an instruction of `count` operands accesses memory in `role`: through a memory operand or a frame slot at a position of that role, or by an access its row's effect states |
| [`staged`](#staged) | whether an instruction of an expansion writes what may be a secret, and if so each temporary and fixed register it writes marked as holding one: it reads a value that may be one, or memory whose bytes `moved` states secret |
| [`writes_public`](#writes_public) | whether an instruction of an expansion writes a register that holds no secret, as the address a constant is materialised into for a secret instruction does |
| [`scratch_bits`](#scratch_bits) | the bits of the value a rule's temporary `index` of class `k` holds: the widest view of it the positions naming it take, each at the bottom of the register, 0 for its whole register where some position names the register whole, a member of it or through a view placed above the bottom, or uses it as an address |
| [`untying`](#untying) | the encoding an instruction of row `r` and operands `ops` is made in where the build admits one that reads apart the operand the row reads and writes as one, as avx's `vmulps xmm2, xmm0, xmm1` for sse's `mulps`, so allocation places no copy to keep the value read, nil where it is made as selected |

---

## Functions

### fresh_secret

```mach
pub fun fresh_secret(st: *State, mt: *Match, dest: u32, md: Metadata) bool
```

whether every register a rule's expansion makes of its own may hold a secret, but for those the instructions made
prove public after (`publish`): a result of the instruction it is rooted at may be, or its secret mark states its
results. a materialisation into `dest` makes a constant, public whoever uses it. the mark of an instruction that gives
no results, as a store, a copy or a fill, states the memory it writes and reads, never its addresses or length, so
there each holds what the instructions writing it read (`staged`)

### publish

```mach
pub fun publish(st: *State, list: Slice[Instruction], fresh: *u32) err[*Error]
```

state public each register of `fresh` that an expansion's instructions prove holds no secret: every instruction
writing it derives it from immediates, symbols, fixed globals and other registers proved so alone (`formed.derived`),
as the indices of a shuffle loaded from read-only data. it is read off the instructions made, never stated by a rule.
each keeps its mark where one of its writes derives nothing, and all do in an expansion that transfers control, whose
instructions do not run in order

| Parameter | |
| :--- | :--- |
| `st` | the selection |
| `list` | the instructions made, in order |
| `fresh` | the registers the expansion made of its own, NONE where it made none |
| **returns** | ok, or why the marks could not be made |

### moves_secret

```mach
pub fun moves_secret(st: *State, mt: *Match, md: Metadata) bool
```

whether the memory a rule's expansion reads holds what its root's secret mark states: the root gives no results, so
the mark states its memory, and its row reads memory, as a copy's source. a word an expansion loads there is then
the data it moves, never bookkeeping

### accesses

```mach
pub fun accesses(op: mirl.machine.instruction.Opcode, ops: *Operand, count: u32, role: masc.core.operand.Role) bool
```

whether an instruction of `count` operands accesses memory in `role`: through a memory operand or a frame slot at a
position of that role, or by an access its row's effect states

### staged

```mach
pub fun staged(st: *State, op: mirl.machine.instruction.Opcode, ops: *Operand, count: u32, fresh: *u32, hot: *Hot, moved: bool) res[bool, *Error]
```

whether an instruction of an expansion writes what may be a secret, and if so each temporary and fixed register it
writes marked as holding one: it reads a value that may be one, or memory whose bytes `moved` states secret. an
address is formed from public registers or refused, so it passes on nothing, and neither does a constant

### writes_public

```mach
pub fun writes_public(st: *State, op: mirl.machine.instruction.Opcode, ops: *Operand, count: u32) bool
```

whether an instruction of an expansion writes a register that holds no secret, as the address a constant is
materialised into for a secret instruction does. it is then not marked secret, so the mark states what it writes

### scratch_bits

```mach
pub fun scratch_bits(st: *State, r: *Rule, index: u8, k: Class) u64
```

the bits of the value a rule's temporary `index` of class `k` holds: the widest view of it the positions naming it
take, each at the bottom of the register, 0 for its whole register where some position names the register whole,
a member of it or through a view placed above the bottom, or uses it as an address. no row of the expansion then
reads a bit of it above those bits, which is what a value of them states (`mf.virtual`)

### untying

```mach
pub fun untying(st: *State, r: *masc.core.row.Row, ops: *Operand, count: u32) *Encoding
```

the encoding an instruction of row `r` and operands `ops` is made in where the build admits one that reads apart the
operand the row reads and writes as one, as avx's `vmulps xmm2, xmm0, xmm1` for sse's `mulps`, so allocation places
no copy to keep the value read, nil where it is made as selected. the encoding is the one the encoding stage would
write (`encode.chosen`), so a function that requires constant time keeps its rows' timing. a merge a clearing names
keeps its tie, as the fusing stage reads its row once registers are allocated

