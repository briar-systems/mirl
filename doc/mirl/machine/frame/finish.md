[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **finish**

# mirl.machine.frame.finish

the writing of a laid out frame

the framed function is made anew through the function's maker: the input's
virtual registers, slots and blocks, then a slot for each saved register.
the prologue opens the entry block, an epilogue comes before every exit,
and an exit of a row whose returns leave through a routine is the frame
code's leave through it in place of the return,
each dynamic allocation is expanded through the target's frame code, and
every other instruction is copied. a spill, reload or slot address is
copied as a copy is, for the lowering of copies to make its store, load or
add under a scratch that liveness of the framed function shows free. each
move of
the stack or frame pointer and each save and restore states its call frame
rule beside the instruction that makes it true, as mink's frame record with
each register numbered by masc's dwarf column under the build's context. a
row whose code no unwinder walks states none, and a row whose encoding
states the prologue alone marks the prologue's end and states no epilogue's
rules, unless it states epilogue scopes, as windows' arm64 codes do, and
then marks where each epilogue begins, its rules and its end before the
return. the saves the layout marks pushed are pushed first and popped last.
under an encoding whose unwinder reads an epilogue by its shape every one
releases the stack in the code's own form, pops behind it or none. every
instruction copied holds the input's operands in place, so the input is
unchanged but for its operand storage, which moves to the framed function
once it is written.

Source: [`src/machine/frame/finish.mach`](../../../../src/machine/frame/finish.mach)

Uses types from [`mirl.machine.frame.code`](code.md), [`mirl.machine.frame.lay`](lay.md), [`mirl.machine.frame.scavenge`](scavenge.md), [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a frame was not written |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`finish`](#finish) | write a laid out frame |

---

## Types

### Error

```mach
pub tag Error: u8 {
    lay:        mirl.machine.frame.lay.Error;
    code:       mirl.machine.frame.code.Error;
    made:       mirl.machine.function.Error;
    operand:    Instruction;
    dropped:    Instruction;
    moved:      Instruction;
    rebased:    Instruction;
    unnumbered: masc.core.register.Id;
    scaled:     Offset;
    scavenge:   mirl.machine.frame.scavenge.Error;
    clobbered:  masc.core.register.Id;
}
```

why a frame was not written

| Case | Payload | |
| :--- | :--- | :--- |
| `lay` | `mirl.machine.frame.lay.Error` | the layout was refused |
| `code` | `mirl.machine.frame.code.Error` | the target's frame code refused a move |
| `made` | `mirl.machine.function.Error` | the function's maker refused a virtual register, slot or block |
| `operand` | `Instruction` | a dynamic allocation whose register is not a register of the file, or an inline block binding more operands than one block may, at this instruction |
| `dropped` | `Instruction` | an instruction naming a slot the layout dropped |
| `moved` | `Instruction` | an inline block that moves the stack pointer and names a slot addressed off it |
| `rebased` | `Instruction` | an inline block that writes the base register and names a slot addressed off it |
| `unnumbered` | `masc.core.register.Id` | a register a call frame rule names that masc's dwarf column does not number under the build's context |
| `scaled` | `Offset` | a call frame rule at an offset that scales, which mink's frame records state no rule for but by expression bytes |
| `scavenge` | `mirl.machine.frame.scavenge.Error` | the emergency slots the frame needs were not counted |
| `clobbered` | `masc.core.register.Id` | a location an epilogue writes that its return reads, as a flag a convention returns a tag's case in, or one it may write where masc leaves its row's footprint undecided |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### finish

```mach
pub fun finish(a: *std.allocator.Allocator, f: *Function, p: *Plan, code: *Admitted, landing: Emits, wrap: *Wrap) res[Framed, Error]
```

write a laid out frame

| Parameter | |
| :--- | :--- |
| `a` | the allocator the framed function takes |
| `f` | the function the plan was laid out for, unchanged on a refusal, and left no operand storage once framed |
| `p` | the plan, whose layout moves into the result |
| `code` | the target's frame code bound to the build's selection |
| `landing` | what the function begins with ahead of its prologue, the target's entry landing or none |
| `wrap` | where the frame is set up |
| **returns** | the framed function, or why it was refused |

