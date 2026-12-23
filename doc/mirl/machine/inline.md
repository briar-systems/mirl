[mirl](../README.md) / [machine](README.md) / **inline**

# mirl.machine.inline

inline assembly blocks in the machine form

selection hands masc the text and operands of an ir block under the context
its function is encoded under, widened by the selection the block states
(`mirl.target.head`), an operand placed by its value as masc's choice of the
places selection offers it, which masc settles, and keeps what masc parsed
as one `Inline`, which
the machine instruction standing for the block names as its opcode, as an
instruction names its row. the instruction has one operand per operand of
the block, in order: a virtual register of the constraint's class for a
register the block reads or writes, tied for one it reads and writes, an
address whose base holds the bound address for memory, and an immediate for
a constant. what the block itself writes of the register file, each name's
operand left out, is masc's footprint of it, answered once here. what it
reads beyond its operands is no value of the function's, since a block is
handed the function's values only through its operands, so the block states
no read: a read held at the block would keep a register from an operand the
block reads there, and a data directive that declares what it writes reads
every register. selection states the writes as the instruction's implicit
locations, so liveness
keeps no value in a register the block writes across it and the frame saves
a preserved register it writes. a footprint masc leaves undecided, as a data
directive that declares nothing it writes, is taken as writing every register
the build's view admits but the stack pointer, the frame pointer and a zero
register, since a block leaves both pointers as it found them, and a frame
that keeps its pointer refuses a block whose footprint writes it. after
allocation, the handover hands masc the block with each operand's location,
and masc encodes it at the builder's cursor, under the block's own context.

Source: [`src/machine/inline.mach`](../../../src/machine/inline.mach)

Uses types from [`mirl.ir.assembly`](../ir/assembly.md), [`mirl.target.head`](../target/head.md).

| Type | | |
| :--- | :--- | :--- |
| [`Inline`](#inline) | `rec` | one block masc parsed |
| [`Inlines`](#inlines) | `rec` | the blocks one selector parsed, each held until the selector is given back, since every form of a function after selection names them |
| [`Error`](#error) | `tag` | why a block was refused |
| [`Unadmitted`](#unadmitted) | `rec` | what a block's selection does not hold of the text masc refused |

| Functions | |
| :--- | :--- |
| [`init`](#init) | an empty holder of parsed blocks, given back with `dnit` |
| [`dnit`](#dnit) | give back every block held |
| [`parse`](#parse) | a block masc reads in `s` under `ctx`, held by `x` |

---

## Types

### Inline

```mach
pub rec Inline {
    block:    masc.inline.Block;
    operands: Slice[masc.inline.Operand];
    writes:   Slice[masc.core.register.Id];
    stack:    masc.core.effect.Stack;
    transfer: masc.core.effect.Transfer;
    context:  *masc.core.state.Context;
    publics:  u32;
    secrets:  u32;
}
```

one block masc parsed

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `masc.inline.Block` | masc's reading of it, which `encode` writes after allocation |
| `operands` | `Slice[masc.inline.Operand]` | its operands as masc was given them, one per operand of the block, their names left out, a chosen one at the place masc settled it at |
| `writes` | `Slice[masc.core.register.Id]` | the registers the block itself writes or leaves unspecified |
| `stack` | `masc.core.effect.Stack` | what the block does to the stack pointer |
| `transfer` | `masc.core.effect.Transfer` | how the block comes back to the instruction after it: by falling through, after a call, or after a trap, as a system call. control that leaves by a jump out of the block or a fault never comes back |
| `context` | `*masc.core.state.Context` | the context it was read under, which it is encoded under |
| `publics` | `u32` | the operands whose memory holds a pointer the ir states reaches storage holding no secret, bit n operand n |
| `secrets` | `u32` | those whose memory holds a pointer the ir states reaches storage holding a secret in every byte |

### Inlines

```mach
pub rec Inlines {
    a:     *std.allocator.Allocator;
    held:  std.collections.vector.Vector[*Inline];
    heads: Heads;
}
```

the blocks one selector parsed, each held until the selector is given back,
since every form of a function after selection names them

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator each is taken from |
| `held` | `std.collections.vector.Vector[*Inline]` | each block, at an address of its own |
| `heads` | `Heads` | the selections they state, read once each |

### Error

```mach
pub tag Error: u8 {
    alloc:      std.allocator.Error;
    parsed:     str;
    unadmitted: Unadmitted;
    head:       mirl.target.head.Error;
    returns;
    switched;
    operands;
    class:    u32;
    narrow:   u32;
    symbolic: u32;
}
```

why a block was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `parsed` | `str` | masc refused the text, with its first diagnostic's wording |
| `unadmitted` | `Unadmitted` | masc refused the text for what the selection the block is read under does not hold, as an instruction of an extension it lacks |
| `head` | `mirl.target.head.Error` | the selection the block states was not read |
| `returns` |  | the block may return from a function that is not naked, which would skip the epilogue that restores the caller's frame |
| `switched` |  | the block switches an execution state, as x86's `.code32`, in a function that is not naked, whose code around the block runs at the state the function is made for |
| `operands` |  | the block binds more operands than one block may |
| `class` | `u32` | the operand at this position binds a value the selection holds in another class than its constraint's |
| `narrow` | `u32` | the operand at this position binds a value wider than the registers masc settled it at, those the instruction takes there |
| `symbolic` | `u32` | the immediate at this position binds an address, which the machine form carries no relocation kind for yet |

### Unadmitted

```mach
pub rec Unadmitted {
    mnemonic: View;
    spelled:  View;
    unmet:    masc.core.unmet.Unmet;
}
```

what a block's selection does not hold of the text masc refused

| Field | Type | |
| :--- | :--- | :--- |
| `mnemonic` | `View` | the mnemonic of the statement refused, a view of the block's own text |
| `spelled` | `View` | the text refused, the mnemonic or one of its operands, a view of the block's own text |
| `unmet` | `masc.core.unmet.Unmet` | what the selection lacks to admit it, by value, as masc words it |

## Functions

### init

```mach
pub fun init(a: *std.allocator.Allocator) Inlines
```

an empty holder of parsed blocks, given back with `dnit`

| Parameter | |
| :--- | :--- |
| `a` | the allocator every block and selection it holds is taken from |
| **returns** | the holder, holding no block |

### dnit

```mach
pub fun dnit(x: *Inlines)
```

give back every block held

### parse

```mach
pub fun parse(x: *Inlines, b: *mirl.ir.assembly.Assembly, constraints: *masc.inline.Constraint, s: *masc.core.set.Set, t: *Target, ctx: *masc.core.state.Context, f: *Format, fp: masc.core.register.Id, naked: bool) res[*Inline, Error]
```

a block masc reads in `s` under `ctx`, held by `x`

| Parameter | |
| :--- | :--- |
| `x` | where the block is held |
| `b` | the ir block, its text and operands |
| `constraints` | what masc reads each operand under, at its index: a stated operand's constraint, and the choice selection offers for one placed by its value, which the block's operands hold settled after |
| `s` | the target's instruction set |
| `t` | the target, whose set the selection the block states is read in |
| `ctx` | the context its function is encoded under |
| `f` | the object format the block is encoded into, whose dialect the text is read in, nil for a system that states none |
| `fp` | the convention's frame pointer, rf.NONE for a row with none |
| `naked` | its function states `naked`, so the block may return from it |
| **returns** | the block with what its footprint answers, or why masc refused it |

