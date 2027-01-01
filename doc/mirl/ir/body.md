[mirl](../README.md) / [ir](README.md) / **body**

# mirl.ir.body

the edits of a function body that keep its use lists, edges and value
binding records in step

every edit takes what it may fail on first, so a refusal leaves the body as
it was. a use list holds an entry per operand or argument that names the
value, and a block's predecessor list an entry per edge into the block. each
operand and argument holds the position of its use entry and each entry the
operand or argument, and each edge holds the position of its predecessor
entry and each entry the edge, so an entry goes in constant time, the last
one taking its place and its own back-pointer moving with it. the
instructions of a block are linked both ways. every insert, erase, move and
replacement costs a constant plus the instruction's own operands and edges.

an edit that takes an entry out first checks the entry is the operand,
argument or edge it takes out and that the last entry's back-pointer names
the last position, so lists out of step refuse the edit where it finds them
(`Error.listed`, `Error.preceded`) in every build, not only under the
verifier. the body is then not left as it was, and the compile stops.

a record lives in the body's pool and stands in a run: each instruction holds
the run just before it and each block the run at its end, linked through the
pool, so every edit re-anchors a run in constant time. an instruction placed
before another takes that one's run, and one appended takes the block's end
run. an erased instruction leaves its run to the instruction after it, and a
moved one takes its run along. a value's bound list names the pool position
of every record that reads it, so when the value goes, through an erase, a
replacement or a removed parameter, its records follow it or become
unavailable without a walk of the body. only an instruction moved down
(`sink`) walks, over what it reached from its old place and no longer does,
and only where a record reads its result.

`builder_make` is the builder's own: every other module makes instructions
through mirl.build, and places, replaces and erases them here.

Source: [`src/ir/body.mach`](../../../src/ir/body.mach)

Uses types from [`mirl.ir.opcode.row`](opcode/row.md).

| Type | | |
| :--- | :--- | :--- |
| [`Ending`](#ending) | `rec` | how a block ends |
| [`Retyped`](#retyped) | `tag` | how a value's old contents are read from it once it takes a new type |
| [`Records`](#records) | `tag` | what a replacement does with the records that read the value it replaces |
| [`Source`](#source) | `rec` | an edge of a branch, by the branch and its position among its edges |
| [`Mark`](#mark) | `rec` | how far a body's lists reach, so a refused edit can be taken back to it |

| Functions | |
| :--- | :--- |
| [`revision`](#revision) | the revision a body stands at, which every change moves: an analysis that holds facts of the body compares it to the revision it found them at |
| [`edited`](#edited) | count an edit of a body that these functions did not make |
| [`noted`](#noted) | count a write made in place, outside these functions, to the operation, immediates or metadata of instruction i and nothing else of the body |
| [`name_free`](#name_free) | give back a name the module owns |
| [`name_value`](#name_value) | give a value the name the text form prints it by, in place of any it had |
| [`name_block`](#name_block) | give a block the name the text form prints it by, in place of any it had |
| [`block`](#block) | make a block |
| [`block_data`](#block_data) | what a block is, its lists valid until the body next changes |
| [`ending`](#ending-1) | how a block ends, read in place |
| [`add_parameter`](#add_parameter) | add a parameter to a block, and its argument to every edge into it |
| [`remove_parameter`](#remove_parameter) | remove an unused parameter from a block, and its argument from every edge into it |
| [`place_entry`](#place_entry) | state where a function's entry parameters arrive, one place per parameter, once the abi legalisation has made them its pieces |
| [`unspecified`](#unspecified) | whether value `v` of body `b` is the constant `unspecified`, which code holds only as the value a store writes |
| [`constant`](#constant) | the value that stands for a constant in a function, the same one each time |
| [`value_data`](#value_data) | what a value is, its use list valid until the body next changes |
| [`uses`](#uses) | every operand and argument that names a value, valid until the body next changes |
| [`builder_make`](#builder_make) | make an instruction, typed by its opcode's row and placed in no block, for mirl.build alone |
| [`instruction_data`](#instruction_data) | what an instruction is, its lists valid until the body next changes |
| [`result`](#result) | the result of an instruction at a position, none past its last |
| [`prove`](#prove) | add a proof to a function's table (doc/analysis/proofs.md), entered at block `entry`, or at none for a proof that holds nowhere (`function.NO_PROOF_ENTRY`) |
| [`promise`](#promise) | add the proof of a promise of a function's declaration to its table (doc/analysis/proofs.md): parameter `k`, which the declaration promises apart, is apart for the whole call, so the proof is entered at the entry block |
| [`arrives`](#arrives) | state which parameter of a placed entry (`place_entry`) is the one promise's proof `proof` is of, whole in one piece |
| [`declared`](#declared) | the position in the signature of the parameter the entry's parameter `at` is, which the declaration's facts name: its own until the abi legalisation places the entry, and then the one of the promise whose proof says it arrives there, none where no proof does |
| [`hold`](#hold) | add the proof of a held result to a function's table (doc/analysis/proofs.md): value `v`, which a callee's result became, holds a fresh pointer at the members `at` go down, entered at the entry block |
| [`stands`](#stands) | whether value `v` stands in body `b`: a result of a placed instruction or a parameter of a block not erased |
| [`holds_proof`](#holds_proof) | whether proof `k` of body `b` holds anywhere: its entry not erased, and a held result's value standing |
| [`set_metadata`](#set_metadata) | replace an instruction's metadata record whole |
| [`builder_bind`](#builder_bind) | bind a variable at a point of a block, for mirl.build alone |
| [`rebind`](#rebind) | give a record what it reads from now on, its point and variable kept, so a pass salvages a record whose value is going or makes it unavailable |
| [`rename`](#rename) | give a record another variable, its point, piece and what it reads kept, as an inliner ties the records of a copy to the copy's own variables |
| [`split`](#split) | split a record into the parts of a composite binding at its point, as a pass that splits the value it reads into several does, so no part is lost to the split |
| [`salvage`](#salvage) | what a record reads once the instruction defining its value goes: the same variable through a step over that instruction's first operand, by the step row that names its opcode, before the steps it already had, or unavailable when no row applies or it reads no instruction's result |
| [`salvage_bound`](#salvage_bound) | rebind every record that reads a value whose defining instruction goes to what it reads salvaged, again while the value it then reads goes too, and unavailable where no step row applies |
| [`retype`](#retype) | give a value a new type, as a legalisation does that holds every value of a type the target lacks in one it has, with the records that read it |
| [`append`](#append) | place a detached instruction at the end of a block, after the records there |
| [`insert`](#insert) | place a detached instruction just before a placed one, after the records standing before it, which stand before the new one from then on |
| [`forget`](#forget) | leave bits of a variable unavailable where a block begins, but those a record already there gives, as a pass does that lets an edge into the block pass by records the other ways into it run |
| [`hand`](#hand) | move the records standing before a placed instruction, and before each past it up to a later one of its block, to stand before that one, in their order and ahead of the records already there, as a pass that builds values at the head of a block makes its variables read them from where they are built |
| [`store_binding`](#store_binding) | turn a value binding record into the storage form: its variable is bound to the storage an instruction's result addresses, which describes it at every point, and the record stands nowhere from then on, so no point reads it as unavailable |
| [`relocate`](#relocate) | move a placed instruction to just before another placed one, which must stand where the first one's operands already do: the edit checks no dominance, and the verifier refuses a body where it does not hold |
| [`sink`](#sink) | move a placed instruction down to just before another placed one, a place that no longer stands at every point the old one did |
| [`replace`](#replace) | replace every use of a value by another value of the same type |
| [`substitute`](#substitute) | move one instruction's uses of a value, as operands and as arguments, to another value |
| [`erase`](#erase) | take an instruction out of its body: out of its block, the use list of every value it uses and the predecessor list of every block it branches to |
| [`remove_dead`](#remove_dead) | take instructions and block parameters out of the body together, which only each other use |
| [`supplant`](#supplant) | put a detached instruction in a placed one's slot, move every use and record of each of the placed one's results to the result at the same position, and erase the placed one, whose records stand before the new one |
| [`retarget`](#retarget) | move an edge of an instruction to another block, passing new arguments |
| [`reroute`](#reroute) | move edges to a block whose parameters take the arguments they carry, each edge keeping its arguments |
| [`move`](#move) | move the instructions of a block from one of them on to the end of another, with the records standing before them and at the block's end, after the records at the other's end |
| [`split_block`](#split_block) | split a block in two at one of its instructions: a new block takes that instruction and every one after it, in order, with the records standing before them and at the block's end, and the block ends where it stood, holding no terminator until one is placed |
| [`erase_block`](#erase_block) | take a block out of its body, its parameters with it |
| [`erase_unreached`](#erase_unreached) | take a set of blocks out of the body with every instruction they hold |
| [`splice`](#splice) | put the block one branch alone enters in that branch's place: every use and record of its parameters moves to the argument the edge passes, the branch is erased, the block's instructions take its slot with its records after the branch's, and the block is erased |
| [`mark`](#mark-1) | where a body's lists end now |
| [`rewind`](#rewind) | take back every block, value and instruction made since a mark, leaving the body as it was at the mark |

---

## Types

### Ending

```mach
pub rec Ending {
    last:       Instruction;
    terminated: bool;
}
```

how a block ends

| Field | Type | |
| :--- | :--- | :--- |
| `last` | `Instruction` | its last instruction, `NO_INSTRUCTION` for none |
| `terminated` | `bool` | whether that one is a terminator |

### Retyped

```mach
pub tag Retyped: u8 {
    bits;
    step: Step;
    lost;
}
```

how a value's old contents are read from it once it takes a new type

| Case | Payload | |
| :--- | :--- | :--- |
| `bits` |  | it holds the same bits, as an encoding holds the number it encodes |
| `step` | `Step` | the old contents are this step over it, as a truncation reads a narrow value from the wider carrier holding it in its low bits |
| `lost` |  | no step reads them |

### Records

```mach
pub tag Records: u8 {
    follow;
    unavailable;
}
```

what a replacement does with the records that read the value it replaces

| Case | Payload | |
| :--- | :--- | :--- |
| `follow` |  | the new value's definition dominates the old one's, so it stands at every point a record of the old one does, and the records read it from then on |
| `unavailable` |  | nothing is known of where the new value stands, so the records become unavailable at their points |

### Source

```mach
pub rec Source {
    branch: Instruction;
    edge:   u32;
}
```

an edge of a branch, by the branch and its position among its edges

| Field | Type | |
| :--- | :--- | :--- |
| `branch` | `Instruction` | the instruction holding the edge |
| `edge` | `u32` | the edge's position among its edges |

### Mark

```mach
pub rec Mark {
    blocks:       u32;
    values:       u32;
    instructions: u32;
    points:       u32;
}
```

how far a body's lists reach, so a refused edit can be taken back to it

| Field | Type | |
| :--- | :--- | :--- |
| `blocks` | `u32` | its number of blocks |
| `values` | `u32` | its number of values |
| `instructions` | `u32` | its number of instructions |
| `points` | `u32` | its number of value binding records |

## Functions

### revision

```mach
pub fun revision(b: *Body) u64
```

the revision a body stands at, which every change moves: an analysis that holds facts of the body compares it to the
revision it found them at

### edited

```mach
pub fun edited(b: *Body)
```

count an edit of a body that these functions did not make. code that writes a body's records in place, outside
them, counts its edit here itself, which the journal cannot describe, so every analysis of the body is found again

### noted

```mach
pub fun noted(b: *Body, i: Instruction)
```

count a write made in place, outside these functions, to the operation, immediates or metadata of instruction i and
nothing else of the body

### name_free

```mach
pub fun name_free(a: *std.allocator.Allocator, name: opt[View]) err[std.allocator.Error]
```

give back a name the module owns

### name_value

```mach
pub fun name_value(m: *Module, f: Function, v: Value, name: opt[View]) err[Error]
```

give a value the name the text form prints it by, in place of any it had

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `v` | the value |
| `name` | the name, which is copied, or none to print it by number |
| **returns** | ok, or why it was refused |

### name_block

```mach
pub fun name_block(m: *Module, f: Function, k: Block, name: opt[View]) err[Error]
```

give a block the name the text form prints it by, in place of any it had

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block |
| `name` | the name, which is copied, or none to print it by number |
| **returns** | ok, or why it was refused |

### block

```mach
pub fun block(m: *Module, f: Function, parameters: Slice[Declaration]) res[Block, Error]
```

make a block

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function whose body takes the block |
| `parameters` | its parameters, in order |
| **returns** | the block, the entry when it is the body's first, or why it was refused |

### block_data

```mach
pub fun block_data(m: *Module, f: Function, k: Block) res[BlockData, Error]
```

what a block is, its lists valid until the body next changes

### ending

```mach
pub fun ending(m: *Module, f: Function, k: Block) res[Ending, Error]
```

how a block ends, read in place

### add_parameter

```mach
pub fun add_parameter(m: *Module, f: Function, k: Block, declared: Declaration, incoming: Slice[Value]) res[Value, Error]
```

add a parameter to a block, and its argument to every edge into it

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block |
| `declared` | the parameter |
| `incoming` | the argument each edge into the block passes, one per entry of its predecessor list and in that order |
| **returns** | the parameter, or why it was refused |

### remove_parameter

```mach
pub fun remove_parameter(m: *Module, f: Function, k: Block, index: u32) err[Error]
```

remove an unused parameter from a block, and its argument from every edge
into it. every record that reads it becomes unavailable

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block |
| `index` | the parameter's position |
| **returns** | ok, or why it was refused |

### place_entry

```mach
pub fun place_entry(m: *Module, f: Function, places: Slice[Placed]) err[Error]
```

state where a function's entry parameters arrive, one place per parameter,
once the abi legalisation has made them its pieces. no piece is a promised
parameter until `arrives` says so

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `places` | one place for each entry parameter, in order, copied |
| **returns** | ok, or why it was refused |

### unspecified

```mach
pub fun unspecified(m: *Module, b: *Body, v: Value) bool
```

whether value `v` of body `b` is the constant `unspecified`, which code holds only as the value a store writes

### constant

```mach
pub fun constant(m: *Module, f: Function, c: Constant) res[Value, Error]
```

the value that stands for a constant in a function, the same one each time.
a fixed address stands in no function, which forms one as `inttoptr`

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `c` | the constant |
| **returns** | its value, or why it was refused |

### value_data

```mach
pub fun value_data(m: *Module, f: Function, v: Value) res[ValueData, Error]
```

what a value is, its use list valid until the body next changes

### uses

```mach
pub fun uses(m: *Module, f: Function, v: Value) res[Slice[Use], Error]
```

every operand and argument that names a value, valid until the body next changes

### builder_make

```mach
pub fun builder_make(m: *Module, f: Function, r: *mirl.ir.opcode.row.Row, req: Request, md: Metadata) res[Instruction, Error]
```

make an instruction, typed by its opcode's row and placed in no block, for
mirl.build alone

its operands and arguments are used from now on, and each of its edges is
an entry in its target's predecessor list.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function whose body takes it |
| `r` | the row of its opcode |
| `req` | what it is made from, whose lists are copied |
| `md` | its metadata record |
| **returns** | the instruction, or why it was refused |

### instruction_data

```mach
pub fun instruction_data(m: *Module, f: Function, i: Instruction) res[InstructionData, Error]
```

what an instruction is, its lists valid until the body next changes

### result

```mach
pub fun result(m: *Module, f: Function, i: Instruction, index: u32) res[opt[Value], Error]
```

the result of an instruction at a position, none past its last

### prove

```mach
pub fun prove(m: *Module, f: Function, entry: u32) res[u32, Error]
```

add a proof to a function's table (doc/analysis/proofs.md), entered at block `entry`, or at none for a proof that
holds nowhere (`function.NO_PROOF_ENTRY`)

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `entry` | the block the guard's taken edge enters |
| **returns** | the proof, by its place in the table, or why it was refused: an entry the body holds no block of, or a table that holds the most proofs a function holds already |

### promise

```mach
pub fun promise(m: *Module, f: Function, k: u32) res[u32, Error]
```

add the proof of a promise of a function's declaration to its table (doc/analysis/proofs.md): parameter `k`, which
the declaration promises apart, is apart for the whole call, so the proof is entered at the entry block

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the parameter's position |
| **returns** | the proof, by its place in the table, or why it was refused: a parameter the declaration does not promise apart, a body with no entry block, or a table with no place free (`filed`) |

### arrives

```mach
pub fun arrives(m: *Module, f: Function, proof: u32, at: u32) err[Error]
```

state which parameter of a placed entry (`place_entry`) is the one promise's proof `proof` is of, whole in one piece

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `proof` | the proof, by its place in the table |
| `at` | the position of the entry's parameter |
| **returns** | ok, or why it was refused: a proof that is no promise's, or an entry not placed or of no such parameter |

### declared

```mach
pub fun declared(b: *Body, at: u32) opt[u32]
```

the position in the signature of the parameter the entry's parameter `at` is, which the declaration's facts name: its
own until the abi legalisation places the entry, and then the one of the promise whose proof says it arrives there,
none where no proof does

### hold

```mach
pub fun hold(m: *Module, f: Function, v: Value, at: Slice[u32]) res[u32, Error]
```

add the proof of a held result to a function's table (doc/analysis/proofs.md): value `v`, which a callee's result
became, holds a fresh pointer at the members `at` go down, entered at the entry block

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `v` | the value |
| `at` | the members from it down to the pointer, at most `function.MOST_HELD` |
| **returns** | the proof, by its place in the table, or why it was refused: a value the body does not hold, a path past the most a proof holds, a body with no entry block, or a table with no place free (`filed`) |

### stands

```mach
pub fun stands(b: *Body, v: Value) bool
```

whether value `v` stands in body `b`: a result of a placed instruction or a parameter of a block not erased

### holds_proof

```mach
pub fun holds_proof(b: *Body, k: usize) bool
```

whether proof `k` of body `b` holds anywhere: its entry not erased, and a held result's value standing

### set_metadata

```mach
pub fun set_metadata(m: *Module, f: Function, i: Instruction, md: Metadata) err[Error]
```

replace an instruction's metadata record whole

the secrecy mark may be raised and never lowered, so the secrecy of a
declared row's results cannot drift from it. the kept mark likewise may be
set and never taken off.

### builder_bind

```mach
pub fun builder_bind(m: *Module, f: Function, k: Block, before: Instruction, binding: Binding, piece: Bits, reads: Reads) err[Error]
```

bind a variable at a point of a block, for mirl.build alone

the record stands just before an instruction of the block, after the
records already there, or at the block's end. reading a value is no use of
it.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block |
| `before` | the instruction of the block it stands before, `NO_INSTRUCTION` for the block's end |
| `binding` | the variable, an entry of the module's debug table |
| `piece` | the bits of the variable it gives, point.WHOLE for all of them |
| `reads` | what it gives them from its point on |
| **returns** | ok, or why it was refused |

### rebind

```mach
pub fun rebind(m: *Module, f: Function, r: u32, reads: Reads) err[Error]
```

give a record what it reads from now on, its point and variable kept, so a
pass salvages a record whose value is going or makes it unavailable

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `r` | the record's position among the body's records, as a value's bound list names it |
| `reads` | what it gives the variable from its point on |
| **returns** | ok, or why it was refused |

### rename

```mach
pub fun rename(m: *Module, f: Function, r: u32, binding: Binding) err[Error]
```

give a record another variable, its point, piece and what it reads kept, as
an inliner ties the records of a copy to the copy's own variables

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `r` | the record's position among the body's records |
| `binding` | the variable, an entry of the module's debug table |
| **returns** | ok, or why it was refused, the record left as it was |

### split

```mach
pub fun split(m: *Module, f: Function, r: u32, parts: Slice[Part]) err[Error]
```

split a record into the parts of a composite binding at its point, as a pass
that splits the value it reads into several does, so no part is lost to the
split

the record gives the first part and each other part is a record of its own
just after it, in order, of the same variable, so a pass later rewrites or
salvages one part and leaves the others. where the record gives the whole
variable and records after it in its run give bits of the parts again, the
parts keep only the bits those leave, as in a join.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `r` | the record's position among the body's records |
| `parts` | the parts, at least one, no two sharing a bit, each inside the bits the record gives |
| **returns** | ok, or why it was refused, the body left as it was |

### salvage

```mach
pub fun salvage(m: *Module, f: Function, r: Reads) res[Reads, Error]
```

what a record reads once the instruction defining its value goes: the same
variable through a step over that instruction's first operand, by the step
row that names its opcode, before the steps it already had, or unavailable
when no row applies or it reads no instruction's result

the operand dominates the instruction, which dominates the record, so the
salvaged record stands where the record stood. the caller rebinds it.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `r` | what the record reads |
| **returns** | what it reads salvaged, or why the expression could not be made |

### salvage_bound

```mach
pub fun salvage_bound(m: *Module, f: Function, v: Value, steps: Slice[u8], params: Slice[u8]) err[Error]
```

rebind every record that reads a value whose defining instruction goes to what it reads salvaged, again while
the value it then reads goes too, and unavailable where no step row applies

what else goes with it is marked by the caller: an instruction whose mark in `steps` is 0, and a parameter of a
block other than the entry whose mark in `params` is 0. a mark past the end of its list keeps its instruction or
parameter, so empty lists say only this one goes, for a caller that takes out one instruction at a time.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `v` | the value whose instruction goes |
| `steps` | each instruction's mark |
| `params` | each value's mark, read for parameters |
| **returns** | ok, or why it was refused |

### retype

```mach
pub fun retype(m: *Module, f: Function, v: Value, ty: Type, how: Retyped) err[Error]
```

give a value a new type, as a legalisation does that holds every value of a
type the target lacks in one it has, with the records that read it

a record keeps giving its variable what it gave: through the step before its
own expression where `how` states one, through its own expression where the
value keeps its bits and that expression applies to the new type, and
unavailable otherwise, so no record reads a value through an expression
made for another type. its uses are the caller's to rewrite.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `v` | the value |
| `ty` | its new type |
| `how` | how its old contents are read from it |
| **returns** | ok, or why it was refused, the body left as it was |

### append

```mach
pub fun append(m: *Module, f: Function, k: Block, i: Instruction) err[Error]
```

place a detached instruction at the end of a block, after the records there

### insert

```mach
pub fun insert(m: *Module, f: Function, before: Instruction, i: Instruction) err[Error]
```

place a detached instruction just before a placed one, after the records
standing before it, which stand before the new one from then on

### forget

```mach
pub fun forget(m: *Module, f: Function, k: Block, binding: Binding, piece: Bits) err[Error]
```

leave bits of a variable unavailable where a block begins, but those a record already there gives, as a pass does
that lets an edge into the block pass by records the other ways into it run

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block |
| `binding` | the variable, an entry of the module's debug table |
| `piece` | its bits, point.WHOLE for all of them |
| **returns** | ok, or why it was refused |

### hand

```mach
pub fun hand(m: *Module, f: Function, from: Instruction, to: Instruction) err[Error]
```

move the records standing before a placed instruction, and before each past it
up to a later one of its block, to stand before that one, in their order and
ahead of the records already there, as a pass that builds values at the head
of a block makes its variables read them from where they are built. the edit
checks no dominance, and the verifier refuses a record whose value does not
stand at its new point

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `from` | the first placed instruction records are taken from |
| `to` | a placed instruction after it in its block |
| **returns** | ok, or why it was refused |

### store_binding

```mach
pub fun store_binding(m: *Module, f: Function, r: u32, at: Instruction) err[Error]
```

turn a value binding record into the storage form: its variable is bound to
the storage an instruction's result addresses, which describes it at every
point, and the record stands nowhere from then on, so no point reads it as
unavailable. a pass that moves a variable's value into memory does this in
place of letting its record lose the value

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `r` | the record's position among the body's records |
| `at` | the placed instruction whose result addresses the storage |
| **returns** | ok, or why it was refused, the body left as it was |

### relocate

```mach
pub fun relocate(m: *Module, f: Function, i: Instruction, before: Instruction) err[Error]
```

move a placed instruction to just before another placed one, which must
stand where the first one's operands already do: the edit checks no
dominance, and the verifier refuses a body where it does not hold. the
records standing before the moved instruction stay where they were, before
the instruction after it, and the records standing before the other one stand
before the moved one from then on. a record that reads a result keeps reading
it, which holds where the new place stands at every point the old one did, as
a place above it does. `sink` is the move to any other.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `i` | the placed instruction, not kept and not a terminator |
| `before` | the placed instruction it goes before, another one, and an instruction asked to go before itself stays |
| **returns** | ok, or why it was refused, the body left as it was |

### sink

```mach
pub fun sink(m: *Module, f: Function, i: Instruction, before: Instruction, d: opt[*Dominance]) err[Error]
```

move a placed instruction down to just before another placed one, a place
that no longer stands at every point the old one did. as for `relocate`, the
edit checks no dominance, and the records standing before the instruction stay
where they were. those before the other one stand between the two from then
on, where they may read the result.

a record the instruction reached without passing the new place is read
salvaged (`salvage`), since the result no longer stands there. every other
record keeps reading the result, and where one way alone leads from the old
place to the new one, a salvaged record that still gave its variable there is
stated again behind the instruction, reading the result. a salvaged record
reads an operand of the instruction, which must stand above it still, so of
several that go down and read each other the last goes first.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `i` | the placed instruction, not kept and not a terminator |
| `before` | the placed instruction it goes before, which its old place stands above wherever a record reads a result of it, and an instruction asked to go before itself stays |
| `d` | the dominance of the body, by which the search for the records the instruction leaves ends at the last one. none has it follow every path past the new place, for a caller whose paths all meet there |
| **returns** | ok, or why it was refused, the instruction where it was and each record right of its variable |

### replace

```mach
pub fun replace(m: *Module, f: Function, old: Value, new: Value, records: Records) err[Error]
```

replace every use of a value by another value of the same type

a record that reads the old value reads the new one when the new one is a
constant, which stands everywhere, or when records says follow, and becomes
unavailable otherwise. a record never refuses a replacement. a public value
taking a secret one's place leaves what used it as secret as its row gives
(`lower`).

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `old` | the value replaced |
| `new` | the value that takes its uses |
| `records` | what the records reading old do |
| **returns** | ok, or why it was refused |

### substitute

```mach
pub fun substitute(m: *Module, f: Function, i: Instruction, old: Value, new: Value) err[Error]
```

move one instruction's uses of a value, as operands and as arguments, to
another value

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `i` | the instruction, which uses old |
| `old` | the value it stops using |
| `new` | the value it uses in old's place, of old's type and no more secret, and where less, what it leaves more secret than its row gives is lowered (`lower`) |
| **returns** | ok, or why it was refused |

### erase

```mach
pub fun erase(m: *Module, f: Function, i: Instruction) err[Error]
```

take an instruction out of its body: out of its block, the use list of
every value it uses and the predecessor list of every block it branches to

the records standing before it stand before the instruction after it, or at
the block's end, and every record that reads one of its results becomes
unavailable at its point. its record stays, erased, so the ids given out
stay valid.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `i` | the instruction, whose results must have no uses |
| **returns** | ok, or why it was refused |

### remove_dead

```mach
pub fun remove_dead(m: *Module, f: Function, items: Slice[Instruction], dead: Slice[Value]) err[Error]
```

take instructions and block parameters out of the body together, which only
each other use

a result or parameter may be used by an instruction taken out, or as the
argument an edge passes for a parameter taken out, so values that only feed
each other leave together. the arguments of the parameters go from every edge
into their blocks. a placed kept instruction is refused, as `erase` refuses
it.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `items` | the instructions, each placed or detached and listed once |
| `dead` | the parameters, of blocks that have not been erased, listed once |
| **returns** | ok, or why it was refused with the body left as it was |

### supplant

```mach
pub fun supplant(m: *Module, f: Function, old: Instruction, new: Instruction) err[Error]
```

put a detached instruction in a placed one's slot, move every use and record
of each of the placed one's results to the result at the same position, and
erase the placed one, whose records stand before the new one. a kept one is
supplanted only by a kept one. a public result taking a secret one's place
leaves what used it as secret as its row gives (`lower`).

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `old` | the placed instruction |
| `new` | the detached one, its results as many and of the same types |
| **returns** | ok, or why it was refused |

### retarget

```mach
pub fun retarget(m: *Module, f: Function, i: Instruction, edge: u32, to: Block, arguments: Slice[Value]) err[Error]
```

move an edge of an instruction to another block, passing new arguments

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `i` | the instruction |
| `edge` | the edge's position among the instruction's edges |
| `to` | the block the edge enters from now on |
| `arguments` | one value per parameter of to, in order |
| **returns** | ok, or why it was refused |

### reroute

```mach
pub fun reroute(m: *Module, f: Function, sources: Slice[Source], to: Block) err[Error]
```

move edges to a block whose parameters take the arguments they carry, each
edge keeping its arguments

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `sources` | the edges |
| `to` | the block they enter from now on |
| **returns** | ok, or why it was refused, the body left as it was |

### move

```mach
pub fun move(m: *Module, f: Function, from: Block, at: Instruction, to: Block) err[Error]
```

move the instructions of a block from one of them on to the end of another,
with the records standing before them and at the block's end, after the
records at the other's end

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `from` | the block they leave |
| `at` | the first instruction moved, one of from's, or `NO_INSTRUCTION` to move only the records at from's end |
| `to` | the block they join, in order |
| **returns** | ok, or why it was refused |

### split_block

```mach
pub fun split_block(m: *Module, f: Function, at: Instruction, parameters: Slice[Declaration]) res[Block, Error]
```

split a block in two at one of its instructions: a new block takes that instruction and every one after it, in
order, with the records standing before them and at the block's end, and the block ends where it stood, holding no
terminator until one is placed. every edge the moved instructions hold keeps its target, and every block they enter
keeps them as its predecessors, so the new block is entered by no edge and each value the block defines before the
split stands in it wherever an edge into it comes from the block. the chains are spliced, so the cost is the place
each moved instruction states and nothing that grows with the rest of the body

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `at` | the first instruction moved, a placed one |
| `parameters` | the new block's parameters, in order |
| **returns** | the new block, or why it was refused with the body left as it was |

### erase_block

```mach
pub fun erase_block(m: *Module, f: Function, k: Block) err[Error]
```

take a block out of its body, its parameters with it

every record that reads a parameter becomes unavailable, and the records the
block holds go with it, since it holds no point any more. its record stays,
erased, so the ids given out stay valid.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `k` | the block, entered by no edge, holding no instruction and with no parameter in use |
| **returns** | ok, or why it was refused |

### erase_unreached

```mach
pub fun erase_unreached(m: *Module, f: Function, blocks: Slice[Block]) err[Error]
```

take a set of blocks out of the body with every instruction they hold

no edge from outside the set enters it and the entry is not in it, so no
path from the entry reaches any of its instructions and none of them can
run. a kept instruction goes with them, since it never runs. the set's
values may use each other in any order, and no instruction outside it uses
one.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `blocks` | the blocks, each listed once and not erased |
| **returns** | ok, or why it was refused with the body left as it was |

### splice

```mach
pub fun splice(m: *Module, f: Function, jump: Instruction) err[Error]
```

put the block one branch alone enters in that branch's place: every use and
record of its parameters moves to the argument the edge passes, the branch
is erased, the block's instructions take its slot with its records after the
branch's, and the block is erased. a public argument standing for a secret
parameter leaves what used it as secret as its row gives (`lower`)

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `jump` | a placed instruction of one edge and no used result, the only edge into a block other than its own and the entry |
| **returns** | ok, or why it was refused, the body left as it was |

### mark

```mach
pub fun mark(m: *Module, f: Function) res[Mark, Error]
```

where a body's lists end now

### rewind

```mach
pub fun rewind(m: *Module, f: Function, at: Mark) err[Error]
```

take back every block, value and instruction made since a mark, leaving the
body as it was at the mark

what was made since may be used, entered, listed and read by a record only
by what was made since, and a record made since stands in a block made
since, so what came before is left exactly as it was. it never allocates.

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `at` | a mark of the body |
| **returns** | ok, or why it was refused with the body left as it was, or the first release the allocator refused once everything was taken back |

