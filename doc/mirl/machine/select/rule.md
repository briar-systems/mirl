[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **rule**

# mirl.machine.select.rule

the rule schema a target's selection table fills in

a target supplies one table and nothing else. a rule is an ir pattern, a
guard, a machine expansion and a cost. of the rules for one opcode whose
guard holds, the one of least cost is chosen, and of rules of one cost the
first in table order. typing and effect facts are read from the ir opcode
rows and from masc's rows, never restated in a rule: an immediate's range is
its row position's, and the extensions a rule needs are its rows'
requirements, which the target's selection admits or not.

Source: [`src/machine/select/rule.mach`](../../../../src/machine/select/rule.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md), [`mirl.ir.opcode.row`](../../ir/opcode/row.md), [`mirl.ir.opcode.rule`](../../ir/opcode/rule.md), [`mirl.ir.type.table`](../../ir/type/table.md), [`mirl.machine.class`](../class.md), [`mirl.machine.instruction`](../instruction.md), [`mirl.machine.vstate`](../vstate.md).

| Type | | |
| :--- | :--- | :--- |
| [`Node`](#node) | `rec` | an ir instruction a pattern covers |
| [`Opcodes`](#opcodes) | `rec` | the opcodes a node is among |
| [`Nodes`](#nodes) | `rec` | nodes as a pointer to static nodes and a count |
| [`Slot`](#slot) | `rec` | a position of a node |
| [`Datum`](#datum) | `rec` | a constant an expansion reads from read-only data that no ir value holds, as the mask x86's andpd clears a float's sign with |
| [`Former`](#former) | `def` | a datum computed from a rule's root, for a constant operand an instruction cannot encode and the root states, as the vector of indices rvv's vrgather reads, which a shuffle's lane list makes |
| [`Ref`](#ref) | `tag` | a value a guard or an expansion names |
| [`Width`](#width) | `tag` | the width a tested integer or pointer has against the target's general register |
| [`Test`](#test) | `rec` | a type test of a guard |
| [`Tests`](#tests) | `rec` | tests as a pointer to static tests and a count |
| [`Bits`](#bits) | `tag` | the bits of a value a test of a width counts |
| [`Typed`](#typed) | `rec` | a type as a type test reads it |
| [`Tested`](#tested) | `tag` | the type of a tested value |
| [`Match`](#match) | `rec` | what a guard hook is given: the instructions a rule matched |
| [`Hook`](#hook) | `def` | a guard's computation, for what the tests cannot state |
| [`Hooks`](#hooks) | `rec` | hooks as a pointer to static hooks and a count |
| [`Derive`](#derive) | `def` | an immediate computed from a constant, such as the upper bits a pair of instructions splits a wide constant into |
| [`Compute`](#compute) | `def` | an immediate computed from what a rule matched, its instructions or, for a constant's rule, the constant, none where the match gives none, as the lane a vextract names, the selector a shuffle's lanes make or a mask constant's bits |
| [`Derived`](#derived) | `rec` | an immediate computed from a constant |
| [`Reach`](#reach) | `def` | whether an instruction reaches a symbol in place, under the target's address model, as x86-64 reaches one by its distance from the instruction's own address |
| [`Symbolic`](#symbolic) | `rec` | a constant address as a symbol operand |
| [`Fresh`](#fresh) | `rec` | a temporary register an expansion makes |
| [`Scratch`](#scratch) | `rec` | a temporary register of a class of the target's register file |
| [`Member`](#member) | `rec` | one member of a temporary of a tuple class, as the low or the high half of a pair, which a copy of the expansion writes a word into or reads one from |
| [`Partnered`](#partnered) | `rec` | the address of an instruction an expansion emits, as the partner a low part's relocation names |
| [`Forms`](#forms) | `rec` | the immediate an operand takes for each ir ordering, a target's mapping of the ir's orderings onto its own forms, as the aq and rl bits of an amo |
| [`Ordered`](#ordered) | `rec` | an immediate read through the ordering a node states: the join of every ordering immediate its ir row holds, as a compare and exchange's success and failure, mapped by the forms |
| [`Tie`](#tie) | `rec` | a register an instruction reads and writes, one location for both: the value of an operand read in it and a result of the root written back, as the value amocas compares memory with and gives the old value in |
| [`Passed`](#passed) | `rec` | a register of the target's default convention row, by the bank of its kind and its place there, as the first argument register of a call |
| [`Factor`](#factor) | `tag` | how far the index of a built address is scaled, as a power of two |
| [`Addressed`](#addressed) | `rec` | a memory operand an expansion builds from the values of the pattern, as x86's [b + i*s + d], its parts each optional |
| [`Part`](#part) | `tag` | one part of the address an access's form names, for an encoding whose instruction takes the address as operands of its own, as aarch64's base register and offset immediate |
| [`Written`](#written) | `rec` | a register read as an operand's value and written as a covered node's result, as the base an indexed access writes back |
| [`Indexed`](#indexed) | `rec` | the register of an index the instruction scales by 1 \<\< `by` or not at all, refused at any other scale |
| [`Scaled`](#scaled) | `rec` | 1 where an index is scaled by 1 \<\< `by`, 0 where it is not scaled, refused at any other scale |
| [`Source`](#source) | `tag` | where an emitted operand comes from |
| [`Sources`](#sources) | `rec` | sources as a pointer to static sources and a count |
| [`Implied`](#implied) | `rec` | a register an emitted instruction reads or writes beyond its operands and row, as the call of a runtime function reads its argument register |
| [`Implieds`](#implieds) | `rec` | implied registers as a pointer to static ones and a count |
| [`Stated`](#stated) | `tag` | the configuration state an instruction of an expansion runs under, as a vector instruction's element width, grouping and vector length |
| [`Configure`](#configure) | `def` | a hook computing the state an instruction runs under from a match, none where it cannot |
| [`Callee`](#callee) | `tag` | what a call an expansion makes calls, which picks the registers it leaves undefined |
| [`Emit`](#emit) | `rec` | one machine instruction of an expansion |
| [`Emits`](#emits) | `rec` | an expansion as a pointer to static instructions and a count |
| [`Guard`](#guard) | `rec` | a property of the code an object states to its loader, as the gnu property note's aarch64 bti and x86 ibt and shstk bits, which a link keeps only where every input states it |
| [`Guards`](#guards) | `rec` | guards as a pointer to static guards and a count |
| [`Landing`](#landing) | `rec` | what code begins with where an indirect branch may arrive, which branch target identification requires of its target, and what the object states of it |
| [`AddressForm`](#addressform) | `rec` | one address form of a target: a way its instructions name memory, which completes every rule that names an access |
| [`AddressForms`](#addressforms) | `rec` | address forms as a pointer to static forms and a count |
| [`Kinded`](#kinded) | `rec` | the expansion of one kind of form |
| [`Kinds`](#kinds) | `rec` | kinds as a pointer to static ones and a count |
| [`Access`](#access) | `rec` | the memory a rule accesses, at the address each of the target's forms completes it with |
| [`Rule`](#rule) | `rec` | one rule |
| [`Rules`](#rules) | `rec` | rules as a pointer to static rules and a count |
| [`Holder`](#holder) | `tag` | a register class of the target |
| [`Hold`](#hold) | `rec` | which class holds a value of a type, under a condition of the build |
| [`Holds`](#holds) | `rec` | holds as a pointer to static holds and a count |
| [`Table`](#table) | `rec` | a target's selection table |
| [`Case`](#case) | `rec` | how a set writes and reads a flag mach's own convention returns a tag's case in (doc/machine/convention.md), set for case 1 and clear for case 0 |
| [`Turn`](#turn) | `rec` | a branch or a select on a register holding a case read from its flag, written as the one on the flag |
| [`Turns`](#turns) | `rec` | turns as a pointer to static turns and a count |
| [`Cases`](#cases) | `rec` | cases as a pointer to static cases and a count |

| Functions | |
| :--- | :--- |
| [`takes`](#takes) | whether a node matches an instruction of an opcode: its own, or any of those it is among |
| [`commutes`](#commutes) | whether a node matches its two operands either way round: as the opcodes it is among state, else as the shared algebra table states of its opcode |
| [`holds`](#holds-1) | whether a type test holds of a value, the one reading of a test there is: selection asks it of a match, the served check of a row's packed instance, and the timing questions of an instruction no match was made of |
| [`tested`](#tested-1) | a value's type as a type test reads it |
| [`form`](#form) | the immediate of an ordering under a mapping |
| [`expansions`](#expansions) | how many expansions a rule has: its own, and one per further kind of form its access takes |
| [`expansion_of`](#expansion_of) | expansion `i` of a rule, below `expansions`, its own first |
| [`case_of`](#case_of) | the case of `cs` for flag `flag`, none where the set states none |
| [`holder_class`](#holder_class) | the class a holder names in `file`, none for a hardware class of no row of it |
| [`never_spilled`](#never_spilled) | whether the holds give a class a policy that never spills its values |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MAX_NODES` | `u32` | `8` | the most nodes a pattern has |
| `MAX_FRESH` | `u32` | `8` | the most temporaries an expansion makes |
| `MAX_DATUM` | `u32` | `128` | the most bytes a datum holds, the widest vector register a target holds: rvv's under zvl1024b |
| `NO_IMPLIED` | `Implieds` | `Implieds{...}` | the implied registers of an instruction that states none |
| `NO_EMITS` | `Emits` | `Emits{...}` | no instructions, as the landing of a set whose indirect jumps land anywhere |
| `NO_GUARDS` | `Guards` | `Guards{...}` | no guards, for a set whose objects state no property of their code |
| `NO_LANDING` | `Landing` | `Landing{...}` | no landing, for a set whose indirect branches land anywhere |
| `NO_KINDS` | `Kinds` | `Kinds{...}` | no further kinds, for a rule every form completes with its own expansion |
| `CASE_VALUES` | `u8` | `3` | the most registers a pattern of a case takes as `value`, by its slot's index |
| `NO_CASES` | `Cases` | `Cases{...}` | no cases |

## Types

### Node

```mach
pub rec Node {
    opcode:    mirl.ir.opcode.row.Opcode;
    parent:    u8;
    operand:   u8;
    result:    u8;
    constants: u32;
    user:      bool;
    exchanged: bool;
    form:      Form;
    among:     *Opcodes;
    reads:     u32;
}
```

an ir instruction a pattern covers

node 0 is the root, the instruction selected. every other node covers the
value one operand of an earlier node reads, an instruction of the same block
whose result is that value. a covered instruction whose results the pattern
alone uses emits nothing of its own. one that is used elsewhere as well is
selected again for those uses, so only an instruction that neither traps nor
touches memory may be covered that way.

a node that is a user covers no definition: it is another instruction of
the same block that reads the value the parent reads, as the increment of a
base a post-indexed access writes back. it matches the first such
instruction in the order of the value's uses that no earlier node matched.

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `mirl.ir.opcode.row.Opcode` | the ir opcode it is an instance of |
| `parent` | `u8` | the node whose operand it covers, below its own index, ignored for the root |
| `operand` | `u8` | the operand of the parent it covers |
| `result` | `u8` | which of its results the parent reads, or for a user, the operand at which it reads the parent's |
| `constants` | `u32` | one bit per operand that must be a constant, operand 0 lowest |
| `user` | `bool` | the node is a user of the parent's operand, not its definition |
| `exchanged` | `bool` | the node matches its opcode with its first two operands taken the other way round, every slot, constant bit and child of the node naming them in the pattern's order: a relation with no opcode of its own, as `a > b`, is the pattern of its converse, `lt(b, a)`. the opcode reads two operands of one type, so a type test of either reads the same type |
| `form` | `Form` | the named form the instruction must be (`mirl.ir.form`), read off it and the definitions of what it reads, `WHOLE` for any instruction of the opcode. any node may name one, as a factor of a multiply that is a splat, and each part of the form past its root is then the node covering that part's operand |
| `among` | `*Opcodes` | the opcodes the node matches, of one operand count, `opcode` one of them, in place of `opcode` alone, nil for that one. the node commutes where they state it (`Opcodes.commutes`), not by `opcode`'s algebra. the root names none, since rules are grouped by the root's opcode |
| `reads` | `u32` | the bits of the integer type operand 0 of the instruction must have, 0 for any type, as an extension from a word |

### Opcodes

```mach
pub rec Opcodes {
    at:       *mirl.ir.opcode.row.Opcode;
    len:      u32;
    commutes: bool;
}
```

the opcodes a node is among

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*mirl.ir.opcode.row.Opcode` | the first opcode |
| `len` | `u32` | how many opcodes |
| `commutes` | `bool` | a node among them is matched both ways round, the expansion reading which way it matched where that changes what it emits, as a comparison's mirrored condition |

### Nodes

```mach
pub rec Nodes {
    at:  *Node;
    len: u32;
}
```

nodes as a pointer to static nodes and a count

### Slot

```mach
pub rec Slot {
    node:  u8;
    index: u8;
}
```

a position of a node

| Field | Type | |
| :--- | :--- | :--- |
| `node` | `u8` | the node, 0 for the root |
| `index` | `u8` | the operand or result |

### Datum

```mach
pub rec Datum {
    bytes: *u8;
    size:  u32;
    align: u32;
}
```

a constant an expansion reads from read-only data that no ir value holds, as
the mask x86's andpd clears a float's sign with. it is bytes, laid out as
they stand in memory, at an alignment. the pool legalisation makes it a
global of the module before selection, for every instruction some rule naming
it may be chosen for (`mirl.legal.pool`), and the engine reads it through that
global's address (`mirl.machine.select.datum`)

| Field | Type | |
| :--- | :--- | :--- |
| `bytes` | `*u8` | the bytes, the first at the lowest address |
| `size` | `u32` | how many, at most MAX_DATUM |
| `align` | `u32` | the alignment of the first, a power of two, as a legacy packed form that faults below 16 asks |

### Former

```mach
pub def Former: fun(*Match, *Datum) bool
```

a datum computed from a rule's root, for a constant operand an instruction
cannot encode and the root states, as the vector of indices rvv's vrgather
reads, which a shuffle's lane list makes. it lays the datum's bytes out at
`Datum.bytes`, which holds MAX_DATUM, sets its size and alignment, and
gives whether the root makes one, a datum that keeps the schema
(`mirl.machine.select.datum.well_formed`). the pool legalisation forms it
before selection from the root alone, a match of one node whose operands
matched as the pattern states them, so a former reads the root's
immediates and the types of its values, never another node, which way round
a commuting root matched, nor a value. a rule naming one is chosen only
where the module holds a global of the bytes it lays out

### Ref

```mach
pub tag Ref: u8 {
    unstated;
    operand: Slot;
    result:  Slot;
    constant;
    datum:  *Datum;
    formed: Former;
}
```

a value a guard or an expansion names

a commutative node (`commutes`) matches its two operands either way round,
and a reference names an operand as the pattern states it.

| Case | Payload | |
| :--- | :--- | :--- |
| `operand` | `Slot` | an operand of a node |
| `result` | `Slot` | a result of a node |
| `constant` |  | the constant a materialisation rule builds |
| `datum` | `*Datum` | a datum, whose address a symbol of an expansion of a rule names (`Symbolic.of`) as it names an address constant's. it names nothing anywhere else |
| `formed` | `Former` | a datum a former computes from the root, named where a datum is |

### Width

```mach
pub tag Width: u8 {
    any;
    register;
    part:  u8;
    whole: u8;
}
```

the width a tested integer or pointer has against the target's general register

| Case | Payload | |
| :--- | :--- | :--- |
| `any` |  | any width its class admits |
| `register` |  | as wide as the register, so one rule serves every register width |
| `part` | `u8` | a part of the register, which is this many times as wide, as a 32-bit word of a 64-bit register |
| `whole` | `u8` | this many registers wide, as a pair holds a value |

### Test

```mach
pub rec Test {
    at:    Ref;
    class: Class;
    lanes: bool;
    width: Width;
}
```

a type test of a guard

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Ref` | the value whose type is tested |
| `class` | `Class` | the class its type must be in, in the ir's typing vocabulary |
| `lanes` | `bool` | the lane type of a vector is tested, and any other type fails |
| `width` | `Width` | the width an integer or pointer type must have against the register, any for a test of the class alone. any other type fails a test of a width |

### Tests

```mach
pub rec Tests {
    at:  *Test;
    len: u32;
}
```

tests as a pointer to static tests and a count

### Bits

```mach
pub tag Bits: u8 {
    none;
    bits: u32;
    every;
}
```

the bits of a value a test of a width counts

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | none, as of a float, an aggregate or an address with no representation, so it passes only a test of any width |
| `bits` | `u32` | this many |
| `every` |  | as many as a test asks for, as of an address whose reader leaves its width open |

### Typed

```mach
pub rec Typed {
    sort: Sort;
    bits: Bits;
}
```

a type as a type test reads it

| Field | Type | |
| :--- | :--- | :--- |
| `sort` | `Sort` | what the test's class reads of it |
| `bits` | `Bits` | what the test's width counts of it |

### Tested

```mach
pub tag Tested: u8 {
    scalar: Typed;
    vector: Typed;
}
```

the type of a tested value

| Case | Payload | |
| :--- | :--- | :--- |
| `scalar` | `Typed` | any type that is no vector |
| `vector` | `Typed` | a vector, by the type of its lanes |

### Match

```mach
pub rec Match {
    module:   *Module;
    body:     *Body;
    function: mirl.ir.id.Function;
    target:   *Target;
    nodes:    [MAX_NODES]mirl.ir.id.Instruction;
    count:    u32;
    swapped:  u32;
    subject:  mirl.ir.id.Value;
}
```

what a guard hook is given: the instructions a rule matched

| Field | Type | |
| :--- | :--- | :--- |
| `module` | `*Module` | the module |
| `body` | `*Body` | the body of the function, which the instructions are of |
| `function` | `mirl.ir.id.Function` | the function selected |
| `target` | `*Target` | the target, whose declared capabilities a hook reads |
| `nodes` | `[MAX_NODES]mirl.ir.id.Instruction` | the ir instruction each node matched, in node order |
| `count` | `u32` | how many nodes matched, 0 for a materialisation rule |
| `swapped` | `u32` | one bit per node whose two operands matched the other way round |
| `subject` | `mirl.ir.id.Value` | the constant a materialisation rule builds |

### Hook

```mach
pub def Hook: fun(*Match) bool
```

a guard's computation, for what the tests cannot state

### Hooks

```mach
pub rec Hooks {
    at:  *Hook;
    len: u32;
}
```

hooks as a pointer to static hooks and a count

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Hook` | the first hook |
| `len` | `u32` | how many hooks |

### Derive

```mach
pub def Derive: fun(i64) i64
```

an immediate computed from a constant, such as the upper bits a pair of
instructions splits a wide constant into

### Compute

```mach
pub def Compute: fun(*Match) opt[i64]
```

an immediate computed from what a rule matched, its instructions or, for a
constant's rule, the constant, none where the match gives none, as the lane a
vextract names, the selector a shuffle's lanes make or a mask constant's bits

### Derived

```mach
pub rec Derived {
    of:   Ref;
    hook: Derive;
}
```

an immediate computed from a constant

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Ref` | the constant |
| `hook` | `Derive` | the computation |

### Reach

```mach
pub def Reach: fun(*Match, mirl.ir.id.Symbol) bool
```

whether an instruction reaches a symbol in place, under the target's address
model, as x86-64 reaches one by its distance from the instruction's own
address

### Symbolic

```mach
pub rec Symbolic {
    of:    Ref;
    kind:  *mink.model.reloc.Kind;
    reach: Reach;
}
```

a constant address as a symbol operand

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Ref` | the address constant, or a datum, whose global's address it names |
| `kind` | `*mink.model.reloc.Kind` | the relocation kind, a row of mink's relocation vocabulary |
| `reach` | `Reach` | whether the instruction reaches the symbol, nil where every symbol the kind names is reached |

### Fresh

```mach
pub rec Fresh {
    index: u8;
    like:  Ref;
}
```

a temporary register an expansion makes

| Field | Type | |
| :--- | :--- | :--- |
| `index` | `u8` | which temporary, below MAX_FRESH, the same index naming the same one |
| `like` | `Ref` | the value whose type gives its class |

### Scratch

```mach
pub rec Scratch {
    index: u8;
    class: *masc.core.register.Class;
}
```

a temporary register of a class of the target's register file

| Field | Type | |
| :--- | :--- | :--- |
| `index` | `u8` | which temporary, below MAX_FRESH, the same index naming the same one as a temporary made by `Fresh` |
| `class` | `*masc.core.register.Class` | a class row of masc's register file for the target, by the handle masc publishes for it |

### Member

```mach
pub rec Member {
    of:     Scratch;
    member: u8;
}
```

one member of a temporary of a tuple class, as the low or the high half of
a pair, which a copy of the expansion writes a word into or reads one from

| Field | Type | |
| :--- | :--- | :--- |
| `of` | `Scratch` | the temporary, of a tuple class, the same index naming the same one as a `Scratch` does |
| `member` | `u8` | which of its members, in the order its class states, as masc states that order for the set and the byte order |

### Partnered

```mach
pub rec Partnered {
    emit: u8;
    kind: *mink.model.reloc.Kind;
}
```

the address of an instruction an expansion emits, as the partner a low
part's relocation names

| Field | Type | |
| :--- | :--- | :--- |
| `emit` | `u8` | the instruction, by its place in the expansion, before this one |
| `kind` | `*mink.model.reloc.Kind` | the relocation kind, a row of mink's relocation vocabulary |

### Forms

```mach
pub rec Forms {
    relaxed: i64;
    acquire: i64;
    release: i64;
    acq_rel: i64;
    seq_cst: i64;
}
```

the immediate an operand takes for each ir ordering, a target's mapping of
the ir's orderings onto its own forms, as the aq and rl bits of an amo

### Ordered

```mach
pub rec Ordered {
    node:  u8;
    forms: *Forms;
}
```

an immediate read through the ordering a node states: the join of every
ordering immediate its ir row holds, as a compare and exchange's success and
failure, mapped by the forms

| Field | Type | |
| :--- | :--- | :--- |
| `node` | `u8` | the node, whose row holds at least one ordering immediate |
| `forms` | `*Forms` | the immediate of each ordering |

### Tie

```mach
pub rec Tie {
    result: u8;
    value:  Slot;
}
```

a register an instruction reads and writes, one location for both: the
value of an operand read in it and a result of the root written back, as
the value amocas compares memory with and gives the old value in

| Field | Type | |
| :--- | :--- | :--- |
| `result` | `u8` | the result of the root written |
| `value` | `Slot` | the operand of a node read |

### Passed

```mach
pub rec Passed {
    kind:  masc.core.register.Kind;
    index: u8;
}
```

a register of the target's default convention row, by the bank of its
kind and its place there, as the first argument register of a call

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `masc.core.register.Kind` | the kind of register the bank holds, as masc's register file names it |
| `index` | `u8` | its place in the bank, 0 for the first |

### Factor

```mach
pub tag Factor: u8 {
    unstated;
    literal: u8;
    derived: Derived;
}
```

how far the index of a built address is scaled, as a power of two

| Case | Payload | |
| :--- | :--- | :--- |
| `literal` | `u8` | by 1 \<\< this |
| `derived` | `Derived` | by 1 \<\< what a hook computes from a constant, as the shift count or the power of two of a multiplier the pattern covers |

### Addressed

```mach
pub rec Addressed {
    base:     opt[Slot];
    fixed:    opt[masc.core.register.Id];
    index:    opt[Slot];
    scale:    Factor;
    disp:     opt[Ref];
    symbol:   opt[Symbolic];
    segment:  opt[masc.core.register.Id];
    relative: bool;
    held:     opt[u8];
    counted:  opt[u8];
    literal:  i64;
    cell:     opt[*mink.model.reloc.Kind];
    table:    opt[*mink.model.reloc.Kind];
    step:     opt[Ref];
    framed:   bool;
    extend:   i64;
}
```

a memory operand an expansion builds from the values of the pattern, as
x86's [b + i*s + d], its parts each optional

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `opt[Slot]` | the value whose register is the base, none for none |
| `fixed` | `opt[masc.core.register.Id]` | a register of masc's file that is the base in place of a value's, as x86's string moves address through rdi and rsi |
| `index` | `opt[Slot]` | the value whose register is the index, none for none |
| `scale` | `Factor` | how far the index is scaled, a literal 0 for an address with none |
| `disp` | `opt[Ref]` | the constant whose bits are the displacement, none for 0 |
| `symbol` | `opt[Symbolic]` | the address constant the displacement is the address of, none for none, which takes the place of a constant displacement |
| `segment` | `opt[masc.core.register.Id]` | a segment register of masc's file the address is formed in, as the thread pointer's fs, none for none |
| `relative` | `bool` | whether the address is formed from the instruction's own, as x86-64's rip-relative address of a symbol |
| `held` | `opt[u8]` | the temporary an earlier instruction of the expansion made that is the base in place of a value's, by its `Fresh` or `Scratch` index, none for none |
| `counted` | `opt[u8]` | the temporary an earlier instruction of the expansion made that is the index in place of a value's, the same way |
| `literal` | `i64` | a fixed displacement added to the rest, as the 0x58 of windows' gs:[0x58], 0 for none |
| `cell` | `opt[*mink.model.reloc.Kind]` | the cell of the module's thread-local index the target's address model names, as windows' _tls_index, as a symbol of this relocation kind, none for none. it takes the place of a constant displacement as `symbol` does |
| `table` | `opt[*mink.model.reloc.Kind]` | the jump table the expansion emits, as the partner of this relocation kind it is laid out at, none for none, as x86-64's rip-relative address of its table. it takes the place of a constant displacement as `symbol` does, and an address names one of `symbol`, `cell` and `table` at most |
| `step` | `opt[Ref]` | the constant the index was offset by before it was scaled, as the 1 of an element `i + 1` or the 16 of a byte index `i + 16`, which enters the displacement scaled, by 1 for an unscaled index, so the address names the index the offset was added to, none for none. it holds where the offset and the index are as wide as the address, as an offset of ptr.add is, whose sum wraps as the address does |
| `framed` | `bool` | whether a base that is a frame slot's address, an alloca's result formed where it is read, stands as the slot itself (`mirl.machine.operand.Address.frame`), so no register holds it and the frame adds the slot's offset into the displacement. a rule sets it where its target's form takes the stack or frame pointer as the base beside what else it names, as x86's indexed [rsp + i*s + d], and the frame forms the address apart where the offset does not fit. it needs a base value and no fixed, held, relative or symbolic part |
| `extend` | `i64` | the target's own code for how a register index narrower than the address is extended to it, as aarch64's sxtw, 0 where the form extends none. only a part names it (`Part.extend`) |

### Part

```mach
pub tag Part: u8 {
    base;
    index: u8;
    disp;
    scaled: u8;
    extend;
}
```

one part of the address an access's form names, for an encoding whose
instruction takes the address as operands of its own, as aarch64's base
register and offset immediate

| Case | Payload | |
| :--- | :--- | :--- |
| `base` |  | the register of the base. a form that writes its base back reads and writes it, the value in and the written result out |
| `index` | `u8` | the register of the index, which the instruction scales by 1 \<\< this or not at all, a form scaling it any other way refused, as aarch64's register offset is shifted by the access's size or not at all |
| `disp` |  | the displacement as an immediate, 0 for a form with none, and the step a post-index form adds to its base after the access |
| `scaled` | `u8` | 1 where the index is scaled by 1 \<\< this, 0 where it is not scaled, and any other scale refused |
| `extend` |  | how the form extends an index narrower than the address, as the form states it (`Addressed.extend`) |

### Written

```mach
pub rec Written {
    node:  u8;
    value: Slot;
}
```

a register read as an operand's value and written as a covered node's
result, as the base an indexed access writes back

| Field | Type | |
| :--- | :--- | :--- |
| `node` | `u8` | the node whose result 0 is written |
| `value` | `Slot` | the operand read |

### Indexed

```mach
pub rec Indexed {
    value:  Slot;
    factor: Factor;
    by:     u8;
}
```

the register of an index the instruction scales by 1 \<\< `by` or not at all,
refused at any other scale

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Slot` | the operand the index is |
| `factor` | `Factor` | how far the form scales it |
| `by` | `u8` | the one scale besides none admitted |

### Scaled

```mach
pub rec Scaled {
    factor: Factor;
    by:     u8;
}
```

1 where an index is scaled by 1 \<\< `by`, 0 where it is not scaled, refused
at any other scale

| Field | Type | |
| :--- | :--- | :--- |
| `factor` | `Factor` | how far the index is scaled |
| `by` | `u8` | the one scale besides none admitted |

### Source

```mach
pub tag Source: u8 {
    unstated;
    value:   Slot;
    view:    Slot;
    result:  u8;
    bits:    Ref;
    derived: Derived;
    symbol:  Symbolic;
    literal: i64;
    fresh:   Fresh;
    scratch: Scratch;
    fixed:   masc.core.register.Id;
    link;
    argument: Passed;
    returned: Passed;
    target:   u8;
    slot;
    partner: Partnered;
    lookup:  *mink.model.reloc.Kind;
    cell:    *mink.model.reloc.Kind;
    width:   Ref;
    register;
    ordered:  Ordered;
    tied:     Tie;
    address:  Addressed;
    count:    Derive;
    table:    *mink.model.reloc.Kind;
    offset:   Derive;
    member:   Member;
    computed: Compute;
    access;
    part:    Part;
    written: Written;
    indexed: Indexed;
    scaled:  Scaled;
    absent;
}
```

where an emitted operand comes from

a constant bound to an immediate stands only where its row position admits
it, and a rule whose constant does not fit is passed over for the next. a
register the calling convention names is read from the convention's row
through `link`, `argument` and `returned`, never named as a fixed register,
so the rule holds under any row the target states.

| Case | Payload | |
| :--- | :--- | :--- |
| `value` | `Slot` | the register holding an operand of a node, a constant there materialised by the table's constant rules |
| `view` | `Slot` | the low lanes of a vector operand of a node, as many as the position's room holds (`mi.vector_room`), read through the view its register holds of the class the position takes, as an xmm position reads the low half of a ymm vector, so no instruction takes them out |
| `result` | `u8` | the register a result of the root is defined in, which holds what the expansion works with until it ends, at as many bits as an instruction of it reads (`mirl.machine.function.widen`) |
| `bits` | `Ref` | a constant's bits as an immediate, a condition's 0 or 1 as a register holds it and any other integer's sign extended from its width |
| `derived` | `Derived` | an immediate computed from a constant |
| `symbol` | `Symbolic` | an address constant as a symbol |
| `literal` | `i64` | a fixed immediate, enumerant or condition |
| `fresh` | `Fresh` | a temporary register |
| `scratch` | `Scratch` | a temporary register of a named class, for a value no operand of the pattern has the type of |
| `fixed` | `masc.core.register.Id` | a register masc's file names, such as a hardwired zero or the thread pointer, never one the convention names |
| `link` |  | the register a call leaves its return address in, the convention's |
| `argument` | `Passed` | an argument register of the convention |
| `returned` | `Passed` | a result register of the convention |
| `target` | `u8` | the machine block an edge of the root leads to |
| `slot` |  | the frame slot the root, an alloca, asks for |
| `partner` | `Partnered` | the address of an earlier instruction of the expansion |
| `lookup` | `*mink.model.reloc.Kind` | the runtime function the target's general dynamic thread-local access calls, as a symbol of this relocation kind |
| `cell` | `*mink.model.reloc.Kind` | the cell of the module's thread-local index the target's address model names, as windows' _tls_index, as a symbol of this relocation kind, for a set whose instructions name a symbol apart from a memory operand, as aarch64's adrp and ldr |
| `width` | `Ref` | the bits of a value's integer type, as an immediate, such as the width of the field a loop on a narrow value works on |
| `register` |  | the bits of the target's general register, as an immediate |
| `ordered` | `Ordered` | an immediate the ordering of a node maps to |
| `tied` | `Tie` | a register read and written, an operand's value in and a result out |
| `address` | `Addressed` | a memory operand built from values of the pattern |
| `count` | `Derive` | an immediate computed from how many edges of the root follow its first, as the bound a jump table's index is tested against |
| `table` | `*mink.model.reloc.Kind` | the address of the jump table the expansion emits, as the partner of this relocation kind it is laid out at |
| `offset` | `Derive` | an immediate computed by a hook from how far the address a materialisation rule builds lies past its symbol, as the offset itself or a part of it, which an offset rule adds |
| `member` | `Member` | one member of a temporary of a tuple class, at a copy or a parallel copy only |
| `computed` | `Compute` | an immediate a hook computes from the instructions matched, as the lane a vextract names, and a rule whose hook gives none is passed over |
| `access` |  | the memory operand the form completing the rule's access builds, for an encoding that takes the address as one operand, as x86's |
| `part` | `Part` | a part of the address the form completing the rule's access names, for an encoding that takes the address as operands of its own, as aarch64's and risc-v's base register and offset |
| `written` | `Written` | a register read and written, an operand's value in and a covered node's result out, which a form writing its base back makes of the base |
| `indexed` | `Indexed` | the register of an index a form scales, which a form makes of a part that asks it |
| `scaled` | `Scaled` | whether an index is scaled, which a form makes of a part that asks it |
| `absent` |  | nothing, at a position the row takes one or none of, as an evex row's opmask and zeroing where it writes every lane  a rule names `access` and `part` only where it names an access (`Rule.access`). each form completing it replaces them with the sources of its own address, so selection never reads them  a symbol source of a relocation kind that carries no offset, as `address.offsets` answers, takes the symbol at its start. a materialisation rule with one builds the symbol's address, and the table's offset rules add the rest after it. any other rule with one is passed over for an address past its symbol.  a jump table is the pseudo `table`, emitted by an expansion with no sources: it takes the blocks of the root's edges after the first as its operands, in order, so the root's first edge is where a bounds check sends an index outside it. only a rule whose guard holds the root's cases to be 0 to their count less one emits one, since entry k is the target of case k |

### Sources

```mach
pub rec Sources {
    at:  *Source;
    len: u32;
}
```

sources as a pointer to static sources and a count

### Implied

```mach
pub rec Implied {
    register: Source;
    write:    bool;
}
```

a register an emitted instruction reads or writes beyond its operands and
row, as the call of a runtime function reads its argument register

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `Source` | the register, a fixed one or one the convention names, as a source of those kinds names it |
| `write` | `bool` | it is written, read otherwise |

### Implieds

```mach
pub rec Implieds {
    at:  *Implied;
    len: u32;
}
```

implied registers as a pointer to static ones and a count

### Stated

```mach
pub tag Stated: u8 {
    none;
    matched: Configure;
}
```

the configuration state an instruction of an expansion runs under, as a
vector instruction's element width, grouping and vector length

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | its register groups turn on none |
| `matched` | `Configure` | the state a hook computes from the instructions matched and their types alone, as rvv's vector type with the lanes of the vector the root gives |

### Configure

```mach
pub def Configure: fun(*Match) opt[mirl.machine.vstate.State]
```

a hook computing the state an instruction runs under from a match, none
where it cannot

### Callee

```mach
pub tag Callee: u8 {
    function;
    descriptor;
}
```

what a call an expansion makes calls, which picks the registers it leaves
undefined

| Case | Payload | |
| :--- | :--- | :--- |
| `function` |  | a function under the convention row of the call it lowers, or under the default row for a call no ir call stands for, which leaves that row's clobbered registers undefined |
| `descriptor` |  | the resolver of a thread-local descriptor, which leaves the registers the row states for it undefined and keeps every other |

### Emit

```mach
pub rec Emit {
    opcode:   mirl.machine.instruction.Opcode;
    operands: Sources;
    implied:  Implieds;
    state:    Stated;
    callee:   Callee;
    system:   bool;
}
```

one machine instruction of an expansion

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `mirl.machine.instruction.Opcode` | a row of masc's catalog for the target, or a pseudo |
| `operands` | `Sources` | one source per operand position, in order |
| `implied` | `Implieds` | the registers it reads and writes beyond them, reads first |
| `state` | `Stated` | the configuration state its register groups run under, which the configure stage establishes |
| `callee` | `Callee` | what it calls, read only where it is a call |
| `system` | `bool` | its memory access reads what the system alone writes, at load or as a thread starts, and no value of the program's, as the thread pointer fs:0 holds or an entry of windows' table of module blocks, so emission states the access public |

### Emits

```mach
pub rec Emits {
    at:  *Emit;
    len: u32;
}
```

an expansion as a pointer to static instructions and a count

### Guard

```mach
pub rec Guard {
    axis:     *Axis;
    landed:   bool;
    requires: masc.core.requirement.Requirement;
}
```

a property of the code an object states to its loader, as the gnu property
note's aarch64 bti and x86 ibt and shstk bits, which a link keeps only where
every input states it

| Field | Type | |
| :--- | :--- | :--- |
| `axis` | `*Axis` | the property's axis in mink's catalog of the target's architecture |
| `landed` | `bool` | it holds only where every indirect branch arrives at a landing, so the object states it only where the build admits every row of the table's landings, and then every function's entry an indirect branch may reach and every jump table target begins with one |
| `requires` | `masc.core.requirement.Requirement` | what the build must meet beside, as x86's shadow stack needs cet, none for a property the landings alone give |

### Guards

```mach
pub rec Guards {
    at:  *Guard;
    len: u32;
}
```

guards as a pointer to static guards and a count

### Landing

```mach
pub rec Landing {
    jump:   Emits;
    entry:  Emits;
    guards: Guards;
}
```

what code begins with where an indirect branch may arrive, which branch
target identification requires of its target, and what the object states
of it. each list reads only literals and fixed registers and is emitted only
where the build admits each of its rows, none for a set whose indirect
branches land anywhere

| Field | Type | |
| :--- | :--- | :--- |
| `jump` | `Emits` | what every block a jump table names begins with, as aarch64's `bti j` and x86's `endbr64` |
| `entry` | `Emits` | what every function's entry an indirect call or jump may reach begins with, ahead of its prologue: one that is address taken, seen past its object, or called by its loader (`mirl.pass.analysis.entered`), as aarch64's `bti c` and x86's `endbr64` |
| `guards` | `Guards` | the properties the object states where the build holds them |

### AddressForm

```mach
pub rec AddressForm {
    nodes:   Nodes;
    address: Addressed;
    kind:    u8;
    back:    opt[u8];
    saves:   u32;
}
```

one address form of a target: a way its instructions name memory, which
completes every rule that names an access

a form is a pattern over the address an access reads. its node 0 stands for
the access, is never matched and reads the address at its operand 0, so its
node 1, where it has one, covers the instruction that computes the address,
as a rule's node covers an operand. the parts of its address name the
operands of its nodes, node 0's operand 0 being the address itself. where a
rule's access is a result of its root, the address the root computes as
lea's, only a form with a node 1 completes it, and its node 1 is the root.

a form that writes its base back writes the result of its node `back` into
the base's register, which the access reads and writes. the node is a
covered one other instructions may read, so every read of its result follows
the access in its block, and the base is read by nothing but the access and
that node, as aarch64's pre-index writes back the address it formed, its
node 1, and post-index the increment of the base by a user of it.

| Field | Type | |
| :--- | :--- | :--- |
| `nodes` | `Nodes` | the pattern, node 0 the access |
| `address` | `Addressed` | the address it names |
| `kind` | `u8` | the encoding it takes, as aarch64's unsigned offset, unscaled, register offset, pre-index and post-index forms are rows of their own. a rule's expansion of the kind completes it, and a rule with none of the kind is not completed by it |
| `back` | `opt[u8]` | the node whose result it writes back into the base's register, none for a form that writes no base back |
| `saves` | `u32` | what it takes off the cost of a rule it completes, never below 0, in the measure of the target's rules |

### AddressForms

```mach
pub rec AddressForms {
    at:  *AddressForm;
    len: u32;
}
```

address forms as a pointer to static forms and a count

### Kinded

```mach
pub rec Kinded {
    kind:      u8;
    expansion: Emits;
}
```

the expansion of one kind of form

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `u8` | the kind |
| `expansion` | `Emits` | the machine instructions a rule emits completed by a form of it |

### Kinds

```mach
pub rec Kinds {
    at:  *Kinded;
    len: u32;
}
```

kinds as a pointer to static ones and a count

### Access

```mach
pub rec Access {
    at:    Ref;
    kinds: Kinds;
}
```

the memory a rule accesses, at the address each of the target's forms
completes it with. the rule is selected as one rule per form, in the order
of the target's forms (`Table.forms`), its nodes followed by the form's,
its sources `access` and `part` the form's address, and its cost less what
the form saves

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Ref` | the address: an operand of a node, or a result of the root, which is then an address the root computes |
| `kinds` | `Kinds` | the expansions of the kinds besides 0, whose expansion is the rule's own, none for a rule of kind 0 alone |

### Rule

```mach
pub rec Rule {
    nodes:     Nodes;
    tests:     Tests;
    orderings: *mirl.ir.opcode.rule.Orderings;
    hook:      Hook;
    order:     Order;
    expansion: Emits;
    cost:      u32;
    access:    opt[Access];
}
```

one rule

| Field | Type | |
| :--- | :--- | :--- |
| `nodes` | `Nodes` | the pattern, its root first, none for a materialisation rule |
| `tests` | `Tests` | the type tests of its guard |
| `orderings` | `*mirl.ir.opcode.rule.Orderings` | the orderings of its root it is chosen for, read as an ordered source reads them, nil when it takes any or its root states none |
| `hook` | `Hook` | the computation of its guard, nil when the tests are the guard |
| `order` | `Order` | the shuffles a rule whose root is one takes, nil where it takes every one its registers and sources hold. what is about to make a shuffle asks the same guard (`mirl.target.vector.takes_order`), so a hook a rule of one node states beside it leaves it out of that answer |
| `expansion` | `Emits` | the machine instructions it emits, in order, for a rule with an access those completed by a form of kind 0 |
| `cost` | `u32` | what the expansion costs in the target's own measure, the same measure across its table, lower chosen first |
| `access` | `opt[Access]` | the memory its instructions access, which the target's forms complete, none for a rule that names no address of its own |

### Rules

```mach
pub rec Rules {
    at:  *Rule;
    len: u32;
}
```

rules as a pointer to static rules and a count

### Holder

```mach
pub tag Holder: u8 {
    hardware: *masc.core.register.Class;
    memory:   *Memory;
}
```

a register class of the target

| Case | Payload | |
| :--- | :--- | :--- |
| `hardware` | `*masc.core.register.Class` | a class row of masc's register file for the target, by the handle masc publishes for it |
| `memory` | `*Memory` | a memory-backed class |

### Hold

```mach
pub rec Hold {
    class:    Class;
    holder:   Holder;
    requires: Condition;
    policy:   Policy;
    narrow:   bool;
    zeroing:  u64;
    signing:  u64;
}
```

which class holds a value of a type, under a condition of the build

the class is the type's default. a type class may have several rows, each
under its own condition, and every build meets exactly one row admitting
each type it reaches, as a format held in float registers under one
extension and in the general registers under another that conflicts with
it. choosing another class is for the rules
or the register allocator, never for the order of rows.

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `Class` | the types it holds, in the ir's typing vocabulary |
| `holder` | `Holder` | the class |
| `requires` | `Condition` | what the build must meet for the row to hold, always for every build |
| `policy` | `Policy` | what the allocator may do with a value of the class, as an i1 held in a flags class never spills and is remade by its producer. every row of one class states one policy |
| `narrow` | `bool` | a value of a type the row holds narrower than its register is its register's low bits alone: no rule of the table reads a bit above them, so a write of at least its bits at the bottom of the register writes all of it and a load of exactly them restores it, whatever either leaves above (`mirl.machine.function.virtual`). false where some rule reads above them, as x86 reads a condition 0 or 1 in its whole register and risc-v an i32 sign extended and a single nan-boxed |
| `zeroing` | `u64` | for a row that is not narrow, the bits of a write at the bottom of its register that zeroes every bit above them, where no rule of the table reads the bits above a value of no more bits but as zeros, as x86 reads a condition 0 or 1 and an integer zero extended: a copy of such a value moves these bits alone, which keeps every bit a rule reads (`mirl.machine.function.Width`). 0 where no write does, or a rule reads those bits otherwise, as risc-v's i32 sign extended |
| `signing` | `u64` | for a row that is neither narrow nor zeroing, the bits whose top bit every value of no more bits has copied into every bit above them, as risc-v holds every integer sign extended and a condition 0 or 1: a spill of such a value keeps these bits alone, which the frame code's load of them, extending their sign, restores whole (`mirl.machine.function.Width`). 0 where values are not so held |

### Holds

```mach
pub rec Holds {
    at:  *Hold;
    len: u32;
}
```

holds as a pointer to static holds and a count

### Table

```mach
pub rec Table {
    rules:     Rules;
    constants: Rules;
    holds:     Holds;
    jump:      Emits;
    tails:     Rules;
    offsets:   Rules;
    shapes:    Hooks;
    landing:   Landing;
    forms:     AddressForms;
    cases:     Cases;
}
```

a target's selection table

| Field | Type | |
| :--- | :--- | :--- |
| `rules` | `Rules` | the rules for ir instructions, this order breaking a tie of cost |
| `constants` | `Rules` | the rules that materialise a constant into a register, chosen as `rules` are, whose result 0 is the register |
| `holds` | `Holds` | which class holds a value of each type, every type the target reaches admitted by exactly one row the build meets, so no order chooses |
| `jump` | `Emits` | an unconditional jump to edge 0's block, which ends the block an edge's copies are given when they cannot precede its branch |
| `tails` | `Rules` | the rules that make a placed call a jump to its callee, which leaves the function as a tail call where the call ends it (`mirl.ir.metadata.Flags.tail`). they are tried in this order against the call's match, the first whose guard holds chosen |
| `offsets` | `Rules` | the rules that add the offset of an address constant past its symbol to result 0, where a constant rule built the symbol's address there through a relocation that carries no offset. they are materialisation rules of the same constant, tried in this order, the first whose guard holds chosen, and none of them takes a symbol |
| `shapes` | `Hooks` | the hooks that read only the types of the values a match names and the root's immediates, never a value, as a vector's width, so a rule guarded by one still serves its operation for every value of its operands (`mirl.machine.select.served`) |
| `landing` | `Landing` | what code begins with where an indirect branch may arrive, and the properties of the code the object states (`Landing`) |
| `forms` | `AddressForms` | the address forms that complete every rule naming an access, in the order its rules are tried, which breaks a tie of cost |
| `cases` | `Cases` | how it writes and reads each flag a convention row returns a tag's case in (`Case`), none for a set whose rows name none |

### Case

```mach
pub rec Case {
    flag:      masc.core.register.Id;
    on:        Emits;
    off:       Emits;
    copy:      Emits;
    read:      Emits;
    turns:     Turns;
    keeps:     Emits;
    constants: Emits;
}
```

how a set writes and reads a flag mach's own convention returns a tag's
case in (doc/machine/convention.md), set for case 1 and clear for case 0.
each sequence names no source but literals, fixed registers, the register
it reads (`value`, of any slot) and the register it writes (`result` 0),
a copy's a scratch register its rows pass bit 0 through, and writes no
location but those and the flags. on, off and copy leave the
flag alike for one case. turns, keeps and constants are patterns the case
stage reads allocated instructions by (`mirl.machine.case`), each operand a
`result` 0 register, a `value` register of node 0 told apart by its slot's
index, below CASE_VALUES, a `target` block, a `literal` it must equal,
`bits`, an immediate it takes, or `access`, a memory operand it takes

| Field | Type | |
| :--- | :--- | :--- |
| `flag` | `masc.core.register.Id` | the flag, as a convention row names it (`Convention.case`) |
| `on` | `Emits` | sets the flag, for a constant case 1 |
| `off` | `Emits` | clears it, for a constant case 0 |
| `copy` | `Emits` | sets it to bit 0 of the register it reads, a case held there, whatever the bits above it hold, as a narrow discriminant's register leaves them undefined |
| `read` | `Emits` | writes the register it writes 1 where the flag is set and 0 where it is clear, every bit of it, reading nothing but the flag |
| `turns` | `Turns` | branches, selects and stores of a register `read` wrote, and the one on the flag each is written as, as x86's `setb` of a byte in memory for the store of `cl` |
| `keeps` | `Emits` | rows writing their result their value register, or the result itself where they name no value, unchanged where that holds 0 or 1 and the immediate's bit 0 is set where they take one, as aarch64's `and w0, w1, #255` and x86's `movzx ecx, cl` |
| `constants` | `Emits` | rows writing their result the immediate, whose bit 0 a `copy` of that register sets the flag to |

### Turn

```mach
pub rec Turn {
    test:   Emits;
    branch: Emits;
    turned: Emits;
}
```

a branch or a select on a register holding a case read from its flag,
written as the one on the flag

| Field | Type | |
| :--- | :--- | :--- |
| `test` | `Emits` | the test of the register the branch reads, value 0, before it with nothing between that touches the flags, none where the branch reads the register itself as value 0, which the turn then takes only where the read goes |
| `branch` | `Emits` | the branch or select, one row |
| `turned` | `Emits` | the one on the flag taken where `branch` is, one row of what `branch` names but the register tested |

### Turns

```mach
pub rec Turns {
    at:  *Turn;
    len: u32;
}
```

turns as a pointer to static turns and a count

### Cases

```mach
pub rec Cases {
    at:  *Case;
    len: u32;
}
```

cases as a pointer to static cases and a count

## Functions

### takes

```mach
pub fun takes(n: *Node, op: mirl.ir.opcode.row.Opcode) bool
```

whether a node matches an instruction of an opcode: its own, or any of those it is among

### commutes

```mach
pub fun commutes(n: *Node) bool
```

whether a node matches its two operands either way round: as the opcodes it is among state, else as the shared
algebra table states of its opcode

### holds

```mach
pub fun holds(t: *Test, v: Tested, register: u32) bool
```

whether a type test holds of a value, the one reading of a test there is: selection asks it of a match, the served
check of a row's packed instance, and the timing questions of an instruction no match was made of

| Parameter | |
| :--- | :--- |
| `t` | the test |
| `v` | the value's type |
| `register` | the bits of the target's general register, 0 where it states none |
| **returns** | whether the test holds |

### tested

```mach
pub fun tested(types: *mirl.ir.type.table.Table, l: *Layout, ty: Type) res[Tested, mirl.ir.type.table.Error]
```

a value's type as a type test reads it

| Parameter | |
| :--- | :--- |
| `types` | the type table |
| `l` | the data layout, which gives the width of an address, none in a space the target gives no width, or nil to take an address to be as wide as any test asks |
| `ty` | the type |
| **returns** | the tested type, or the type table's refusal |

### form

```mach
pub fun form(f: *Forms, o: mirl.ir.opcode.rule.Ordering) i64
```

the immediate of an ordering under a mapping

### expansions

```mach
pub fun expansions(r: *Rule) u32
```

how many expansions a rule has: its own, and one per further kind of form
its access takes

### expansion_of

```mach
pub fun expansion_of(r: *Rule, i: u32) Emits
```

expansion `i` of a rule, below `expansions`, its own first

### case_of

```mach
pub fun case_of(cs: Cases, flag: masc.core.register.Id) opt[*Case]
```

the case of `cs` for flag `flag`, none where the set states none

### holder_class

```mach
pub fun holder_class(file: *masc.core.register.File, h: Holder) opt[mirl.machine.class.Class]
```

the class a holder names in `file`, none for a hardware class of no row of it

### never_spilled

```mach
pub fun never_spilled(holds: Holds, file: *masc.core.register.File, c: mirl.machine.class.Class) bool
```

whether the holds give a class a policy that never spills its values

