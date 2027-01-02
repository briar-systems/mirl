[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **api**

# mirl.machine.select.engine.api

what a caller of selection holds: the index of a target's table, the selector over it, what one selection gives back
and every reason one is refused for

Source: [`src/machine/select/engine/api.mach`](../../../../../src/machine/select/engine/api.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md), [`mirl.ir.module`](../../../ir/module.md), [`mirl.ir.opcode.row`](../../../ir/opcode/row.md), [`mirl.ir.type.table`](../../../ir/type/table.md), [`mirl.machine.alloc.location`](../../alloc/location.md), [`mirl.machine.function`](../../function.md), [`mirl.machine.inline`](../../inline.md), [`mirl.machine.instruction`](../../instruction.md), [`mirl.machine.loop.row`](../../loop/row.md), [`mirl.machine.select.candidates`](../candidates.md), [`mirl.machine.select.form`](../form.md), [`mirl.machine.select.quiet`](../quiet.md), [`mirl.machine.select.reach`](../reach.md), [`mirl.machine.tie`](../../tie.md).

| Type | | |
| :--- | :--- | :--- |
| [`Offence`](#offence) | `rec` | a table that breaks the schema |
| [`Breached`](#breached) | `rec` | a rule whose loop breaks the constraint its body keeps |
| [`Operation`](#operation) | `tag` | what selection was asked to select |
| [`Unmatched`](#unmatched) | `rec` | an operation no rule matches, a missing rule or a missing legalisation |
| [`Error`](#error) | `tag` | why selection refused |
| [`Switched`](#switched) | `rec` | a timing switch opcode selection refused to place |
| [`Undecided`](#undecided) | `rec` | a machine instruction selection made whose transfer is undecided |
| [`Assembled`](#assembled) | `rec` | an inline assembly item selection refused |
| [`Calls`](#calls) | `rec` | what call lowering states to the register allocator |
| [`Selected`](#selected) | `rec` | a selected function and the clobbers its calls state |
| [`Index`](#index) | `rec` | a table made ready for one target and instruction set, checked against the schema once per build and read by the selector of every module the build compiles |
| [`Selector`](#selector) | `rec` | the selection of one module over a build's index |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the ir instruction a refusal names, none for one that names none |
| [`clobbers_of`](#clobbers_of) | the clobbers a selected function's calls state |
| [`selected_dnit`](#selected_dnit) | give back a selected function |
| [`init`](#init) | open the selection of one module over a build's index |
| [`dnit`](#dnit) | give back what a selector holds of its own, leaving the index |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_NODES` | `str` | `"rule with no pattern, or a materialisation rule with one"` | what a table breaks, as `Offence.what` words it |
| `TOO_MANY` | `str` | `"pattern of more nodes than MAX_NODES"` |  |
| `UNKNOWN_IR` | `str` | `"node of an opcode the ir has no row for"` |  |
| `LATER_PARENT` | `str` | `"node covering an operand of itself or a later node"` |  |
| `NO_OPERAND` | `str` | `"node covering an operand its parent's row does not have"` |  |
| `TWICE` | `str` | `"operand covered by two nodes"` |  |
| `AMONG` | `str` | `"node among opcodes that is the root, or that are not all of one operand count with its own among them"` |  |
| `UNFORMED` | `str` | `"pattern naming a form whose parts its nodes are not"` |  |
| `NO_EXPANSION` | `str` | `"rule that emits nothing"` |  |
| `WIDE` | `str` | `"emitted instruction of more operands than a row has"` |  |
| `UNKNOWN_NODE` | `str` | `"reference to a node the pattern does not have"` |  |
| `COVERED_VALUE` | `str` | `"register of an operand a node covers"` |  |
| `NO_SUBJECT` | `str` | `"materialisation rule naming a node, or a rule naming the constant"` |  |
| `UNSTATED` | `str` | `"source or reference left unstated"` |  |
| `TEMPORARY` | `str` | `"temporary past MAX_FRESH"` |  |
| `JUMP` | `str` | `"jump that is not one instruction to edge 0"` |  |
| `UNKNOWN_CLASS` | `str` | `"class the target's register file does not have"` |  |
| `LATER_PARTNER` | `str` | `"partner naming an instruction not before it, or past MAX_FRESH"` |  |
| `UNCARRIED` | `str` | `"loop the set's loops do not hold"` |  |
| `UNORDERED` | `str` | `"ordering read of a node whose row states no ordering immediate"` |  |
| `UNCONVENED` | `str` | `"link, argument or result register the target's convention row does not name"` |  |
| `IMPLIED` | `str` | `"implied register that is neither a fixed one nor one the convention names"` |  |
| `UNROWED` | `str` | `"call under a convention row the target does not state"` |  |
| `UNDESCRIBED` | `str` | `"call to a thread-local descriptor's resolver under a row that states no such call"` |  |
| `POLICY` | `str` | `"class whose holds state two policies"` |  |
| `UNREAD_HOLD` | `str` | `"hold whose condition the build cannot read"` |  |
| `STATELESS` | `str` | `"instruction stating a configuration state where its groups turn on none, or none where they turn on one"` |  |
| `TWO_BASES` | `str` | `"address naming two of a value's base, a fixed one and a temporary"` |  |
| `TWO_INDEXES` | `str` | `"address naming a value's index and a temporary"` |  |
| `FRAMELESS` | `str` | `"framed address with no base value, or with a fixed, temporary, relative or symbolic part"` |  |
| `TWO_SYMBOLS` | `str` | `"address naming more than one of a constant's symbol, the thread-local index cell and the jump table"` |  |
| `UNMADE` | `str` | `"address naming a temporary no earlier instruction of the expansion makes"` |  |
| `TABLELESS` | `str` | `"table address in an expansion that emits no table after it, or a table given sources or emitted twice"` |  |
| `OFFSET_SYMBOL` | `str` | `"offset rule taking a symbol"` |  |
| `DATUM` | `str` | `"datum named anywhere but the symbol of an instruction rule's expansion, or of no bytes, more than MAX_DATUM or an alignment no power of two"` |  |
| `LANDING` | `str` | `"landing instruction that is no row, or whose source is neither a literal nor a fixed register"` |  |
| `CASE` | `str` | `"case sequence of an instruction that is no row, or of a source that is neither a literal, a fixed register, the value it reads nor its result, or a read that reads a value or a set that writes a result"` |  |
| `HOT` | `str` | `"expansion writing what may be a secret into more fixed registers than MAX_FRESH"` |  |
| `UNFRAMED` | `str` | `"frame extent on an access whose address is formed from no alloca, which the ir verifier refuses"` |  |
| `UNMARKED` | `str` | `"slot.begin or slot.end whose operand is no alloca's result, which the ir verifier refuses"` |  |
| `COPYING` | `str` | `"copy that is not one register written from one register read"` |  |
| `SPLIT_MARK` | `str` | `"an expansion instruction writes secret memory and a public register, as a store with address writeback does, and one mark cannot state both"` |  |

## Types

### Offence

```mach
pub rec Offence {
    rule:     u32;
    constant: bool;
    what:     str;
}
```

a table that breaks the schema

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `u32` | the rule's index in its list, an offset rule counted after the materialisation rules |
| `constant` | `bool` | the rule is a materialisation or an offset rule, or the jump when `rule` is NONE |
| `what` | `str` | what it breaks |

### Breached

```mach
pub rec Breached {
    rule:     u32;
    constant: bool;
    loop:     *mirl.machine.loop.row.Loop;
    breach:   mirl.machine.loop.row.Breach;
}
```

a rule whose loop breaks the constraint its body keeps

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `u32` | the rule's index in its list |
| `constant` | `bool` | the rule is a materialisation rule |
| `loop` | `*mirl.machine.loop.row.Loop` | the loop |
| `breach` | `mirl.machine.loop.row.Breach` | how its body breaks the constraint |

### Operation

```mach
pub tag Operation: u8 {
    opcode: mirl.ir.opcode.row.Opcode;
    constant;
}
```

what selection was asked to select

| Case | Payload | |
| :--- | :--- | :--- |
| `opcode` | `mirl.ir.opcode.row.Opcode` | an ir instruction of this opcode |
| `constant` |  | a constant to materialise into a register |

### Unmatched

```mach
pub rec Unmatched {
    operation:     Operation;
    instruction:   mirl.ir.id.Instruction;
    operands:      [$length_of(opcode_row.Operands)]Type;
    operand_count: u32;
    results:       [$length_of(opcode_row.Results)]Type;
    result_count:  u32;
}
```

an operation no rule matches, a missing rule or a missing legalisation

| Field | Type | |
| :--- | :--- | :--- |
| `operation` | `Operation` | what it is |
| `instruction` | `mirl.ir.id.Instruction` | the ir instruction, or the one using the constant |
| `operands` | `[$length_of(opcode_row.Operands)]Type` | the types of its first operands, as many as a row fixes |
| `operand_count` | `u32` | how many operands it has |
| `results` | `[$length_of(opcode_row.Results)]Type` | the types of its first results, as many as a row states |
| `result_count` | `u32` | how many results it has |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    module:    mirl.ir.module.Error;
    types:     mirl.ir.type.table.Error;
    table:     Offence;
    breached:  Breached;
    unmatched: Unmatched;
    unheld:    Type;
    ambiguous: Type;
    reach:     mirl.machine.select.reach.Error;
    removed:   mirl.ir.id.Value;
    machine:   mirl.machine.function.Error;
    aggregate: Type;
    unlocated: mirl.machine.alloc.location.Unlocated;
    placed:    Placed;
    transfer:  mirl.ir.id.Instruction;
    lookup;
    cell;
    datum;
    layout:     Type;
    unplaced:   mirl.ir.id.Function;
    undecided:  Undecided;
    unchecked:  mirl.ir.id.Instruction;
    assembly:   Assembled;
    naked:      mirl.ir.id.Instruction;
    switched:   Switched;
    misaligned: Type;
}
```

why selection refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `module` | `mirl.ir.module.Error` | the module refused a read |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read |
| `table` | `Offence` | the table breaks the schema |
| `breached` | `Breached` | a loop of the table breaks the constraint its body keeps, so its eventual success is not guaranteed |
| `unmatched` | `Unmatched` | no rule matches an operation |
| `unheld` | `Type` | no class of the table the build meets holds a value of this type |
| `ambiguous` | `Type` | more than one class of the table the build meets holds a value of this type |
| `reach` | `mirl.machine.select.reach.Error` | a type the target reaches has no class or two in the table |
| `removed` | `mirl.ir.id.Value` | a value whose definition was removed |
| `machine` | `mirl.machine.function.Error` | the machine form refused an instruction the table built |
| `aggregate` | `Type` | a value of an aggregate type, which no register holds |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register a call clobbers that the locations refused, and why |
| `placed` | `Placed` | a piece at a place selection does not carry: an entry's parameter at an operand place, which no call form gives it, or in a flag, a stack piece whose size and offset scale by two scales, or a piece in a flag the table states no case of |
| `transfer` | `mirl.ir.id.Instruction` | a piece form instruction whose expansion neither calls nor returns |
| `lookup` |  | the target's thread lookup function, which the module does not have, or the target states no address model to name it |
| `cell` |  | the cell of the module's thread-local index the target's model names, which the module has as no global, or the target names none |
| `datum` |  | a datum a rule reads, which the module holds no global of, as the pool legalisation makes one for every rule it reads that the engine may choose (`mirl.machine.select.datum`) |
| `layout` | `Type` | the target's layout gives no size for a slot's type |
| `unplaced` | `mirl.ir.id.Function` | a function whose entry has parameters the abi legalisation did not place, so nothing says where they arrive |
| `undecided` | `Undecided` | a machine instruction whose transfer turns on an operand that names no register yet, in the function selection was making, with the source location it was made for |
| `unchecked` | `mirl.ir.id.Instruction` | a division without the checked mark on a target whose division gives a result for a trap its opcode row states, so no test stands before it |
| `assembly` | `Assembled` | an inline assembly item whose block masc refused, or whose operands the machine form does not bind |
| `naked` | `mirl.ir.id.Instruction` | an instruction of a naked function other than an inline assembly item that binds nothing or an unreachable |
| `switched` | `Switched` | a timing switch opcode selection refused to place |
| `misaligned` | `Type` | a load or store of this type stating an alignment below the type's own, on a target that does not carry such an access out, as a packed structure's member on a freestanding aarch64 or risc-v |

### Switched

```mach
pub rec Switched {
    instruction: mirl.ir.id.Instruction;
    why:         str;
}
```

a timing switch opcode selection refused to place

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `mirl.ir.id.Instruction` | the ir instruction |
| `why` | `str` | what of the set's switch it could not place |

### Undecided

```mach
pub rec Undecided {
    undecided: mirl.machine.instruction.Undecided;
    location:  opt[Location];
}
```

a machine instruction selection made whose transfer is undecided

| Field | Type | |
| :--- | :--- | :--- |
| `undecided` | `mirl.machine.instruction.Undecided` | the instruction, in the function selection was making, and why |
| `location` | `opt[Location]` | the source location it was made for, none for none |

### Assembled

```mach
pub rec Assembled {
    instruction: mirl.ir.id.Instruction;
    refusal:     mirl.machine.inline.Error;
}
```

an inline assembly item selection refused

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `mirl.ir.id.Instruction` | the ir instruction |
| `refusal` | `mirl.machine.inline.Error` | why its block was refused |

### Calls

```mach
pub rec Calls {
    rows: Slice[Resolved];
    at:   *Locations;
}
```

what call lowering states to the register allocator

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `Slice[Resolved]` | every convention row of the target resolved for the build, the default first and then the others in the order the target states them, so a call leaves undefined what the row it runs under and its callee name. none for a selection whose calls state no clobbers |
| `at` | `*Locations` | the locations the allocator numbers them by |

### Selected

```mach
pub rec Selected {
    function: mirl.machine.function.Function;
    words:    u32;
    masks:    std.collections.vector.Vector[u64];
    left:     std.collections.vector.Vector[Left];
    lost:     std.collections.vector.Vector[Lost];
    clobbers: std.collections.vector.Vector[Clobber];
    called:   u64;
    ties:     std.collections.vector.Vector[mirl.machine.tie.Choice];
}
```

a selected function and the clobbers its calls state

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `mirl.machine.function.Function` | the machine function |
| `words` | `u32` | the words of one clobber set's mask |
| `masks` | `std.collections.vector.Vector[u64]` | each clobber set's mask over the register rows, one set for each list of clobbered registers its calls state |
| `left` | `std.collections.vector.Vector[Left]` | the registers of those sets whose low bits they leave as they were |
| `lost` | `std.collections.vector.Vector[Lost]` | what each clobber set was made of, which the convention's rows hold |
| `clobbers` | `std.collections.vector.Vector[Clobber]` | one per call it makes that clobbers registers, naming its set |
| `called` | `u64` | the widest alignment the row of any call it makes keeps at the call under the build (`convention.call_align`), 0 for none |
| `ties` | `std.collections.vector.Vector[mirl.machine.tie.Choice]` | the forms its tied instructions may take beside the ones they stand in, for allocation to choose among (`mirl.machine.tie`) |

### Index

```mach
pub rec Index {
    a:          *std.allocator.Allocator;
    isa:        *Isa;
    target:     *Target;
    context:    *masc.core.state.Context;
    convention: *Registers;
    instances:  mirl.machine.select.form.Instances;
    rules:      mirl.machine.select.candidates.Candidates;
    constants:  mirl.machine.select.candidates.Candidates;
    prices:     Prices;
    judge:      mirl.machine.select.quiet.Judge;
}
```

a table made ready for one target and instruction set, checked against
the schema once per build and read by the selector of every module the
build compiles

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator its index came from, which gives it back |
| `isa` | `*Isa` | the record of the target's instruction set: masc's set, the table and the loops it may emit |
| `target` | `*Target` | the target, whose capabilities guard hooks read |
| `context` | `*masc.core.state.Context` | the target's selection under its architecture's state, which admits every row |
| `convention` | `*Registers` | the registers of the target's default convention row, which the table's link, argument and result sources are checked against once, nil for a selection with no convention row |
| `rules` | `mirl.machine.select.candidates.Candidates` | the rules each instruction can match, by its opcode, the shapes of its operands and the type its rules' tests read, each list by cost, the least first, and rules of one cost in table order |
| `constants` | `mirl.machine.select.candidates.Candidates` | the constant rules a constant can match, by its type, in the same order |
| `prices` | `Prices` | what the constant rules state each instruction costs that makes a constant alone, which the allocator weighs making one again by |
| `judge` | `mirl.machine.select.quiet.Judge` | the timing question of the build, which a rule that would put a secret where its timing depends on it is asked (`quiet`) |

### Selector

```mach
pub rec Selector {
    a:       *std.allocator.Allocator;
    index:   *Index;
    inlines: mirl.machine.inline.Inlines;
}
```

the selection of one module over a build's index

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator every selection takes |
| `index` | `*Index` | the build's table, lent for the selector's life |
| `inlines` | `mirl.machine.inline.Inlines` | the inline assembly blocks every selection parsed, which every form of a function after selection names, held until the selector is given back |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[mirl.ir.id.Instruction]
```

the ir instruction a refusal names, none for one that names none. one of an instruction selection was making names that
and its location, as the function it was made in is dropped

### clobbers_of

```mach
pub fun clobbers_of(x: *Selected) Clobbers
```

the clobbers a selected function's calls state

### selected_dnit

```mach
pub fun selected_dnit(x: *Selected) err[std.allocator.Error]
```

give back a selected function

### init

```mach
pub fun init(a: *std.allocator.Allocator, index: *Index) Selector
```

open the selection of one module over a build's index

| Parameter | |
| :--- | :--- |
| `a` | the allocator every selection takes |
| `index` | the build's index, which outlives the selector |
| **returns** | the selector |

### dnit

```mach
pub fun dnit(s: *Selector)
```

give back what a selector holds of its own, leaving the index

