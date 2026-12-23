[mirl](../README.md) / [machine](README.md) / **constraint**

# mirl.machine.constraint

the register constraints of an instruction's row, asked of its operand values

masc states each row's constraints, as an output kept apart from an input
or a register group kept off a mask register, and answers them through
constraint.violated. this is the one place mirl asks it, and mirl states no
constraint of its own. every choice of a location for an operand asks here
and treats a breach as a conflict for that choice: the allocator's
assignment and eviction, the free location copy lowering moves through or
saves into, and the scratch the frame code builds in. the allocation
checker asks it again of every rewritten instruction. a loop is asked of
each of its steps' rows, the step's operands read from the loop's, so a
loop's operands stand against every row they reach. a row whose wider row
the build admits is judged by that row wherever an operand lies past its
own ranges (`mirl.machine.wider`), so the allocator may place a value in a
register only the wider row reaches.

how many registers an operand's group covers can depend on configuration
state no operand holds, as risc-v's vtype decides it. masc's grouping of a
row answers it under the state the instruction states, the set's hooks
reading it under the build's context, and under no state when it states
none, as a whole register load's groups no vtype decides, so mirl restates
no element width and no group length. a row whose groups turn on a state
the instruction does not state is refused by type, never read as one
register a group.

a value whose group covers several registers is one virtual register of the
tuple class masc's group_class names for it under the grouping, as vg2 for
a group of two, numbered by its first member and aligned as the class's
step states, and a virtual register of any other class there is refused.

Source: [`src/machine/constraint.mach`](../../../src/machine/constraint.mach)

Uses types from [`mirl.machine.instruction`](instruction.md), [`mirl.machine.vstate`](vstate.md).

| Type | | |
| :--- | :--- | :--- |
| [`Breach`](#breach) | `tag` | why an instruction's operand values do not stand against its row's constraints |
| [`Constrained`](#constrained) | `rec` | an instruction and its breach |

| Functions | |
| :--- | :--- |
| [`grouping_of`](#grouping_of) | how many registers each operand's groups cover in an instruction of row `r` that states configuration state `state` under the context `ctx`: masc's grouping of the row under the state or none, or why there is none |
| [`grouped`](#grouped) | whether a virtual register of class `k` stands at operand `p` of row `r` under grouping `g` as one value: a class of single registers where the value covers one register or less, a tuple class the position admits, and else the tuple class masc's group_class gives the registers the value covers, as vg2 for vadd.vv's destination under m2, so the value is one virtual register numbered by its group's first member |
| [`asks`](#asks) | whether row `r` under configuration state `state` has anything to ask, so `ask` of it may find a breach whatever values it holds: a constraint, a group past one register, or no grouping at all |
| [`ask`](#ask) | what an instruction of row `r` that states configuration state `state` under the context `ctx`, holding `values`, one per operand of the row, finds of the row's constraints, its grouping and its operands' ranges, none when they stand |
| [`outside`](#outside) | the first operand of row `r` whose value in `values` lies outside its range through the view of `ctx`, none when every one lies in it or `r` reaches every register of its operands' classes the view holds |
| [`short`](#short) | whether an operand of row `r` reaches fewer registers of its class than the view of `ctx` holds, as its register, or a memory operand's base or index |
| [`inline_asks`](#inline_asks) | whether inline block `x` settled an operand at part of its class, which the registers of its instruction are then asked to lie within |
| [`inline_unreached`](#inline_unreached) | the first operand of inline block `x`, given `given`, whose register lies outside the registers masc settled it at under the block's context, none when every one lies within |
| [`stands`](#stands) | what instruction `d` finds under the context `ctx` of the constraints and grouping of each row it stands for with its own operands, each the value instruction.values_of reads, a loop's step's operands read from the loop's, none when they stand |

---

## Types

### Breach

```mach
pub tag Breach: u8 {
    broken:    *masc.core.constraint.Constraint;
    outside:   u32;
    inexact:   *masc.core.constraint.Constraint;
    needs:     u32;
    reserved:  u32;
    grouped:   u32;
    unreached: u32;
}
```

why an instruction's operand values do not stand against its row's constraints

| Case | Payload | |
| :--- | :--- | :--- |
| `broken` | `*masc.core.constraint.Constraint` | a constraint the values break |
| `outside` | `u32` | an operand one of whose groups runs past the last register of its class or starts off its alignment |
| `inexact` | `*masc.core.constraint.Constraint` | a constraint whose answer turns on an element width the grouping does not state, which names the constraint and its sides, where the state no operand holds decides whether the form is reserved |
| `needs` | `u32` | an operand whose groups turn on a configuration state the instruction does not state, which the checker refuses when it is made |
| `reserved` | `u32` | an operand whose groups the instruction's state cannot form, as a widening destination under lmul 8, or a state whose bits encode none |
| `grouped` | `u32` | an operand naming a virtual register of other than the class one value of it is under the grouping (`grouped`), as a register of v where vadd.vv under m2 covers a group of two |
| `unreached` | `u32` | an operand whose register lies past the numbers its range reaches, or among those it excludes, as ymm16 at a vex row, or an inline block's operand whose register lies outside the registers masc settled it at, as xmm16 at a legacy sse row |

### Constrained

```mach
pub rec Constrained {
    instruction: Instruction;
    breach:      Breach;
}
```

an instruction and its breach

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `breach` | `Breach` | why its operand values do not stand |

## Functions

### grouping_of

```mach
pub fun grouping_of(f: *Function, ctx: *masc.core.state.Context, r: *masc.core.row.Row, state: opt[mirl.machine.vstate.State]) res[masc.core.constraint.Grouping, Breach]
```

how many registers each operand's groups cover in an instruction of row
`r` that states configuration state `state` under the context `ctx`:
masc's grouping of the row under the state or none, or why there is none

### grouped

```mach
pub fun grouped(f: *Function, r: *masc.core.row.Row, p: u32, g: masc.core.constraint.Grouping, k: Class) bool
```

whether a virtual register of class `k` stands at operand `p` of row `r`
under grouping `g` as one value: a class of single registers where the
value covers one register or less, a tuple class the position admits, and
else the tuple class masc's group_class gives the registers the value
covers, as vg2 for vadd.vv's destination under m2, so the value is one
virtual register numbered by its group's first member

### asks

```mach
pub fun asks(f: *Function, ctx: *masc.core.state.Context, r: *masc.core.row.Row, state: opt[mirl.machine.vstate.State]) bool
```

whether row `r` under configuration state `state` has anything to ask, so
`ask` of it may find a breach whatever values it holds: a constraint, a
group past one register, or no grouping at all

### ask

```mach
pub fun ask(f: *Function, ctx: *masc.core.state.Context, r: *masc.core.row.Row, state: opt[mirl.machine.vstate.State], values: masc.core.operand.Values) opt[Breach]
```

what an instruction of row `r` that states configuration state `state`
under the context `ctx`, holding `values`, one per operand of the row,
finds of the row's constraints, its grouping and its operands' ranges, none
when they stand

### outside

```mach
pub fun outside(ctx: *masc.core.state.Context, r: *masc.core.row.Row, values: masc.core.operand.Values) opt[u32]
```

the first operand of row `r` whose value in `values` lies outside its range through the view of `ctx`, none when
every one lies in it or `r` reaches every register of its operands' classes the view holds

### short

```mach
pub fun short(ctx: *masc.core.state.Context, r: *masc.core.row.Row) bool
```

whether an operand of row `r` reaches fewer registers of its class than the view of `ctx` holds, as its register,
or a memory operand's base or index

### inline_asks

```mach
pub fun inline_asks(x: *Inline) bool
```

whether inline block `x` settled an operand at part of its class, which
the registers of its instruction are then asked to lie within

### inline_unreached

```mach
pub fun inline_unreached(x: *Inline, given: Slice[Operand]) opt[u32]
```

the first operand of inline block `x`, given `given`, whose register lies
outside the registers masc settled it at under the block's context, none
when every one lies within. a virtual register is not chosen yet

### stands

```mach
pub fun stands(f: *Function, ctx: *masc.core.state.Context, d: *InstructionData, room: *mirl.machine.instruction.Room) opt[Breach]
```

what instruction `d` finds under the context `ctx` of the constraints and
grouping of each row it stands for with its own operands, each the value
instruction.values_of reads, a loop's step's operands read from the
loop's, none when they stand. a row with nothing to ask has its values
read of none

