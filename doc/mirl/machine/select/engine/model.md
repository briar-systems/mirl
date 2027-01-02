[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **model**

# mirl.machine.select.engine.model

the records a selection keeps while it stands on one function

`State` is the whole of it. a block's instructions are chosen for in one walk from its last to its first
(`mirl.machine.select.engine.choose`), which leaves a plan, one `Planned` for each instruction that makes code,
and the plan is then emitted in order (`mirl.machine.select.engine.blocks`), so how an instruction is made is
decided once.

Source: [`src/machine/select/engine/model.mach`](../../../../../src/machine/select/engine/model.mach)

Uses types from [`mirl.ct.oblivious`](../../../ct/oblivious.md), [`mirl.ir.id`](../../../ir/id.md), [`mirl.ir.point`](../../../ir/point.md), [`mirl.machine.frame.code`](../../frame/code.md), [`mirl.machine.function`](../../function.md), [`mirl.machine.tie`](../../tie.md).

| Type | | |
| :--- | :--- | :--- |
| [`Choice`](#choice) | `rec` | the rule an instruction chose and what its pattern matched |
| [`Making`](#making) | `tag` | how an instruction of a block is made |
| [`Planned`](#planned) | `rec` | an instruction of a block code is made for |
| [`Move`](#move) | `rec` | one parallel copy's move into a block parameter |
| [`State`](#state) | `rec` | the state of one function's selection |
| [`Located`](#located) | `rec` | a link-time address a symbol source names |
| [`Hot`](#hot) | `rec` | the fixed registers an instruction of an expansion has written with what may be a secret, which a later one of it then reads |
| [`Stored`](#stored) | `rec` | a variable bound to the storage a slot holds |
| [`Inside`](#inside) | `rec` | bytes of a stack slot: the alloca that makes the slot and where they start in it |
| [`Given`](#given) | `rec` | a result of a block placed by its value that is not in a register the block writes |
| [`Accessed`](#accessed) | `rec` | a load or store's type and the alignment it states |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no index, id or register |
| `INSIDE_DEPTH` | `u32` | `16` | how far a chain of constant offsets from an alloca is followed |
| `MOST_SCRATCH` | `u32` | `4` | the most scratch registers one switch names that selection places |
| `NO_VALUE` | `mirl.ir.id.Value` | `0xffff_ffff` | no value, as `Given.constant` holds for a result read back from a slot |

## Types

### Choice

```mach
pub rec Choice {
    rule:     u32;
    found:    Match;
    consumes: u32;
    tie:      u32;
}
```

the rule an instruction chose and what its pattern matched

| Field | Type | |
| :--- | :--- | :--- |
| `rule` | `u32` | the rule's index in the table |
| `found` | `Match` | what the pattern matched |
| `consumes` | `u32` | one bit per node that emits nothing of its own |
| `tie` | `u32` | the forms its one tied row may take beside it, one past their index in the state's `tying`, 0 for none |

### Making

```mach
pub tag Making: u8 {
    rule: Choice;
    slot: Inside;
    marker;
    timing;
    copy;
    renamed;
    address: Inside;
    assembly;
}
```

how an instruction of a block is made

| Case | Payload | |
| :--- | :--- | :--- |
| `rule` | `Choice` | by the rule chosen for it |
| `slot` | `Inside` | a load or a store of bytes of a stack slot in place, as the reload or the spill of them it is |
| `marker` |  | a marker of where a slot's storage begins or ends, as the pseudo of its slot |
| `timing` |  | a timing switch opcode, as the steps the set's switch states for it |
| `copy` |  | a declassify that declassifies nothing in its function, as a copy |
| `renamed` |  | a pointer read as the integer it is or an integer as the pointer, or an extension none of whose made bits is read, held in its operand's register, as no code |
| `address` | `Inside` | an address a constant number of bytes past an alloca's, as the address of its slot at that displacement |
| `assembly` |  | an inline assembly item, as the row masc read it as |

### Planned

```mach
pub rec Planned {
    root:   mirl.ir.id.Instruction;
    making: Making;
}
```

an instruction of a block code is made for

| Field | Type | |
| :--- | :--- | :--- |
| `root` | `mirl.ir.id.Instruction` | the instruction, the root of its choice where a rule makes it |
| `making` | `Making` | how it is made |

### Move

```mach
pub rec Move {
    dest:   u32;
    source: u32;
    value:  mirl.ir.id.Value;
}
```

one parallel copy's move into a block parameter

| Field | Type | |
| :--- | :--- | :--- |
| `dest` | `u32` | the parameter's register |
| `source` | `u32` | the argument's register, NONE for a constant |
| `value` | `mirl.ir.id.Value` | the argument |

### State

```mach
pub rec State {
    s:         *Selector;
    ctx:       *masc.core.state.Context;
    m:         *Module;
    f:         mirl.ir.id.Function;
    body:      *Body;
    out:       *mirl.machine.function.Function;
    calls:     *Calls;
    own:       *Registers;
    clobbers:  *std.collections.vector.Vector[Clobber];
    masks:     *std.collections.vector.Vector[u64];
    left:      *std.collections.vector.Vector[Left];
    words:     u32;
    sets:      *std.collections.vector.Vector[Lost];
    labels:    u32;
    layout:    Layout;
    implied:   std.collections.vector.Vector[Implicit];
    registers: std.collections.vector.Vector[u32];
    held:      std.collections.vector.Vector[u32];
    blocks:    std.collections.vector.Vector[u32];
    consumed:  std.collections.vector.Vector[bool];
    unread:    std.collections.vector.Vector[bool];
    shared:    std.collections.vector.Vector[u32];
    leaves:    std.collections.vector.Vector[u32];
    position:  std.collections.vector.Vector[u32];
    impure:    std.collections.vector.Vector[u32];
    writing:   std.collections.vector.Vector[u32];
    nest:      Loops;
    nested:    bool;
    plan:      std.collections.vector.Vector[Planned];
    tying:     std.collections.vector.Vector[mirl.machine.tie.Choice];
    ties:      *std.collections.vector.Vector[mirl.machine.tie.Choice];
    targets:   std.collections.vector.Vector[u32];
    moves:     std.collections.vector.Vector[Move];
    loc:       std.collections.vector.Vector[u32];
    pred:      std.collections.vector.Vector[u32];
    ready:     std.collections.vector.Vector[u32];
    todo:      std.collections.vector.Vector[u32];
    firsts:    std.collections.vector.Vector[u32];
    stored:    std.collections.vector.Vector[Stored];
    constant:  std.collections.vector.Vector[bool];
    cells:     std.collections.vector.Vector[bool];
    frames:    std.collections.vector.Vector[u32];
    direct:    std.collections.vector.Vector[u32];
    views:     std.collections.vector.Vector[u32];
    naked:     bool;
    framed:    u32;
    called:    u64;
    timed:     opt[*masc.core.state.Context];
    told:      mirl.ct.oblivious.Facts;
    code:      *mirl.machine.frame.code.Admitted;
    refusal:   Error;
}
```

the state of one function's selection

| Field | Type | |
| :--- | :--- | :--- |
| `calls` | `*Calls` | what the calls state to the allocator |
| `own` | `*Registers` | the registers of the row the function is under, which its entry, its returns and its inline assembly read, nil for a selection with no convention row, where a rule naming one of its registers is refused when it emits |
| `clobbers` | `*std.collections.vector.Vector[Clobber]` | the clobbers stated so far |
| `masks` | `*std.collections.vector.Vector[u64]` | the mask of each clobber set stated so far |
| `left` | `*std.collections.vector.Vector[Left]` | the registers of each set stated so far whose low bits it leaves |
| `words` | `u32` | the words of one set's mask, 0 before the first set |
| `sets` | `*std.collections.vector.Vector[Lost]` | what each set was made of, so what the function's calls state again is located once |
| `labels` | `u32` | how many labels partner operands name so far |
| `layout` | `Layout` | the target's data layout, which sizes slots |
| `implied` | `std.collections.vector.Vector[Implicit]` | the implicit locations of the instruction being made |
| `registers` | `std.collections.vector.Vector[u32]` | per ir value, its virtual register or NONE |
| `held` | `std.collections.vector.Vector[u32]` | per type, the index of the hold that holds it, NONE when unknown |
| `blocks` | `std.collections.vector.Vector[u32]` | per ir block, its machine block or NONE |
| `consumed` | `std.collections.vector.Vector[bool]` | per ir instruction, whether a pattern covers it and it emits nothing |
| `unread` | `std.collections.vector.Vector[bool]` | per ir instruction, whether nothing reads what it computes, so it emits nothing |
| `shared` | `std.collections.vector.Vector[u32]` | per ir instruction, how many node slots of chosen later patterns cover it and read its operands, so the values it reads are kept in registers |
| `leaves` | `std.collections.vector.Vector[u32]` | per ir instruction, how many chosen patterns read a result of it in a register through a node they cover, so it is emitted however its own uses are covered |
| `position` | `std.collections.vector.Vector[u32]` | per ir instruction of the current block, its place in the block |
| `impure` | `std.collections.vector.Vector[u32]` | per place of the current block, how many instructions before it trap or touch memory |
| `writing` | `std.collections.vector.Vector[u32]` | per place of the current block, how many instructions before it trap or touch memory other than by only reading it, which a load that only reads may not move past (`reading`) |
| `nest` | `Loops` | the function's loops, made the first time a choice asks (`nest_of`) |
| `nested` | `bool` | whether `nest` is made |
| `plan` | `std.collections.vector.Vector[Planned]` | how the current block's instructions are made, its last first |
| `tying` | `std.collections.vector.Vector[mirl.machine.tie.Choice]` | the forms of the choices whose tied row may take others, by their `tie`, their instructions not yet made |
| `ties` | `*std.collections.vector.Vector[mirl.machine.tie.Choice]` | the forms of the instructions made so far that may take others (`mirl.machine.tie`) |
| `targets` | `std.collections.vector.Vector[u32]` | the machine block of each edge of the current root |
| `moves` | `std.collections.vector.Vector[Move]` | the current edge's moves |
| `loc` | `std.collections.vector.Vector[u32]` | per virtual register, where a parallel copy holds its value |
| `pred` | `std.collections.vector.Vector[u32]` | per virtual register, the register a parallel copy fills it from |
| `ready` | `std.collections.vector.Vector[u32]` | the parallel copy's destinations free to be written |
| `todo` | `std.collections.vector.Vector[u32]` | the parallel copy's destinations |
| `firsts` | `std.collections.vector.Vector[u32]` | per ir instruction, the first machine instruction made with it as the root of a rule, NONE for one made with none |
| `stored` | `std.collections.vector.Vector[Stored]` | the variables bound to the storage of a slot selection made |
| `constant` | `std.collections.vector.Vector[bool]` | per virtual register, whether the expansion that made it derived it from constants so far (`mirl.machine.select.engine.staging.publish`) |
| `cells` | `std.collections.vector.Vector[bool]` | per virtual register, whether what it derived is the address of a cell |
| `frames` | `std.collections.vector.Vector[u32]` | per ir instruction, the frame slot made for it as an alloca, NONE for none yet |
| `direct` | `std.collections.vector.Vector[u32]` | per ir instruction, 1 or 0, NONE when not yet asked: of a load or a store, whether it reads or writes bytes of a stack slot in place, and of an alloca or an address past one, whether no code is made for it |
| `views` | `std.collections.vector.Vector[u32]` | the slots made within other slots, for those loads and stores |
| `naked` | `bool` | the function states `naked`, so its body is only blocks that bind nothing and its parameters stay where the convention places them |
| `framed` | `u32` | whether the function holds an alloca, whose frame slot a callee could be handed the address of, NONE before a tail call asks |
| `called` | `u64` | the widest alignment a call's row keeps at it so far (`callee_stack`), 0 before the first call |
| `timed` | `opt[*masc.core.state.Context]` | the function's context with the timing modes constant time assumes, which a rule's leak is asked under, none for a function not in constant time |
| `told` | `mirl.ct.oblivious.Facts` | which values the walk of the function's code can tell are public (`mirl.ct.oblivious.told`), empty for a function not in constant time |
| `code` | `*mirl.machine.frame.code.Admitted` | the frame code bound to the selection's context, which moves a register to and from a slot where a load or store is a spill or a reload of the slot's bytes |
| `refusal` | `Error` | why selection stopped: what every step past the public entry points at, since an error passed by value on each step's way through would cost more than the step |

### Located

```mach
pub rec Located {
    symbol: mirl.ir.id.Symbol;
    offset: i64;
}
```

a link-time address a symbol source names

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `mirl.ir.id.Symbol` | the symbol |
| `offset` | `i64` | how far past it the address lies |

### Hot

```mach
pub rec Hot {
    at:    [rule.MAX_FRESH]masc.core.register.Id;
    count: u32;
}
```

the fixed registers an instruction of an expansion has written with what may be a secret, which a later one of it
then reads

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[rule.MAX_FRESH]masc.core.register.Id` | the registers |
| `count` | `u32` | how many there are |

### Stored

```mach
pub rec Stored {
    binding: Binding;
    piece:   mirl.ir.point.Bits;
    slot:    FrameSlot;
}
```

a variable bound to the storage a slot holds

| Field | Type | |
| :--- | :--- | :--- |
| `binding` | `Binding` | the variable |
| `piece` | `mirl.ir.point.Bits` | the bits of it the slot holds |
| `slot` | `FrameSlot` | the slot its storage is |

### Inside

```mach
pub rec Inside {
    alloca: mirl.ir.id.Instruction;
    offset: u64;
}
```

bytes of a stack slot: the alloca that makes the slot and where they start in it

| Field | Type | |
| :--- | :--- | :--- |
| `alloca` | `mirl.ir.id.Instruction` | the alloca |
| `offset` | `u64` | the bytes from its slot's start |

### Given

```mach
pub rec Given {
    result:   mirl.ir.id.Value;
    slot:     u32;
    constant: mirl.ir.id.Value;
    source:   u32;
}
```

a result of a block placed by its value that is not in a register the block writes

| Field | Type | |
| :--- | :--- | :--- |
| `result` | `mirl.ir.id.Value` | the result |
| `slot` | `u32` | the slot the block leaves it in, NONE for a constant or a value the block does not write |
| `constant` | `mirl.ir.id.Value` | the constant it holds where the block placed it as an immediate, NO_VALUE for none |
| `source` | `u32` | the register holding the value the block reads and does not write, NONE for none |

### Accessed

```mach
pub rec Accessed {
    ty:    Type;
    align: u64;
}
```

a load or store's type and the alignment it states

| Field | Type | |
| :--- | :--- | :--- |
| `ty` | `Type` | the type |
| `align` | `u64` | the alignment, in bytes |

