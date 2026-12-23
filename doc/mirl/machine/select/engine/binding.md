[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **binding**

# mirl.machine.select.engine.binding

settling where each operand of an inline assembly item is bound: what masc is offered for it, whether the registers
the block leaves free suffice, and how a result is given back after the block

Source: [`src/machine/select/engine/binding.mach`](../../../../../src/machine/select/engine/binding.mach)

Uses types from [`mirl.ir.assembly`](../../../ir/assembly.md), [`mirl.ir.id`](../../../ir/id.md), [`mirl.machine.inline`](../../inline.md).

| Functions | |
| :--- | :--- |
| [`of_class`](#of_class) | whether virtual register `r` is of class `class` of the set's register file |
| [`give`](#give) | the result `gv` states, defined after its block: read back from its slot, or the constant it holds |
| [`writes_operand`](#writes_operand) | whether block `x` writes or may write its operand `k` |
| [`held_slot`](#held_slot) | a frame slot of its own for a value of type `ty` a block reaches in memory, secret where the value is |
| [`value_secret`](#value_secret) | whether the value operand `o` of block instruction `d` binds, its `arg`th operand where it reads one, or the result it gives, may hold a secret |
| [`offer`](#offer) | the choice masc settles an operand placed by its value at: an immediate where the value it reads, the `arg`th operand of block instruction `d`, is a constant, a register of the class selection holds its type in, and memory |
| [`settled_part`](#settled_part) | whether masc settled an operand at part of the members of a class: a range of them, which the register the value is held in may lie outside of |
| [`within_holder`](#within_holder) | whether a register of class `part` holds whole the value of type `ty` virtual register `held` holds: `held`'s class, or a class viewed in its low bits at least as wide as the value |
| [`crowded`](#crowded) | whether the operands block `x` settles in registers outnumber, in some class, the registers the function may take that the block neither writes nor holds apart: the stack pointer, the frame pointer `fp` and the convention's reserved ones |
| [`demote_last`](#demote_last) | the last operand of block `x` placed by value in a register offered memory in its place, false when none is |

---

## Functions

### of_class

```mach
pub fun of_class(st: *State, r: u32, class: u16) bool
```

whether virtual register `r` is of class `class` of the set's register file

### give

```mach
pub fun give(st: *State, b: u32, gv: *Given, at: mirl.ir.id.Instruction, md: Metadata) err[*Error]
```

the result `gv` states, defined after its block: read back from its slot, or the constant it holds

### writes_operand

```mach
pub fun writes_operand(x: *mirl.machine.inline.Inline, k: usize) bool
```

whether block `x` writes or may write its operand `k`

### held_slot

```mach
pub fun held_slot(st: *State, ty: Type, secret: bool) res[u32, *Error]
```

a frame slot of its own for a value of type `ty` a block reaches in memory, secret where the value is

### value_secret

```mach
pub fun value_secret(st: *State, o: *mirl.ir.assembly.Operand, d: *InstructionData, arg: usize) bool
```

whether the value operand `o` of block instruction `d` binds, its `arg`th operand where it reads one, or the result it
gives, may hold a secret

### offer

```mach
pub fun offer(st: *State, o: *mirl.ir.assembly.Operand, d: *InstructionData, arg: usize) res[masc.inline.Constraint, *Error]
```

the choice masc settles an operand placed by its value at: an immediate where the value it reads, the `arg`th operand
of block instruction `d`, is a constant, a register of the class selection holds its type in, and memory

### settled_part

```mach
pub fun settled_part(m: *masc.inline.Registers) bool
```

whether masc settled an operand at part of the members of a class: a range of them, which the register the value
is held in may lie outside of. a class settled whole, as a view of the class a value is held in, names the value's
register through the view (`mirl.machine.instruction.viewing`)

### within_holder

```mach
pub fun within_holder(st: *State, held: u32, part: u16, ty: Type) bool
```

whether a register of class `part` holds whole the value of type `ty` virtual register `held` holds: `held`'s class,
or a class viewed in its low bits at least as wide as the value

### crowded

```mach
pub fun crowded(st: *State, x: *mirl.machine.inline.Inline, fp: masc.core.register.Id) bool
```

whether the operands block `x` settles in registers outnumber, in some class, the registers the function may
take that the block neither writes nor holds apart: the stack pointer, the frame pointer `fp` and the
convention's reserved ones. every operand in a register and every register the block writes is live across the
block, as the allocator holds an inline write early

### demote_last

```mach
pub fun demote_last(blk: *mirl.ir.assembly.Assembly, x: *mirl.machine.inline.Inline, offered: *masc.inline.Constraint) bool
```

the last operand of block `x` placed by value in a register offered memory in its place, false when none is

