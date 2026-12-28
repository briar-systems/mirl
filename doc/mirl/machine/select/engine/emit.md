[mirl](../../../README.md) / [machine](../../README.md) / [select](../README.md) / [engine](README.md) / **emit**

# mirl.machine.select.engine.emit

appending machine instructions to a block, and making what they name: the virtual register of a value, the frame
slot of an alloca or a placed piece, and the implicit locations of a call

Source: [`src/machine/select/engine/emit.mach`](../../../../../src/machine/select/engine/emit.mach)

Uses types from [`mirl.ir.id`](../../../ir/id.md), [`mirl.machine.function`](../../function.md), [`mirl.machine.instruction`](../../instruction.md), [`mirl.machine.vstate`](../../vstate.md).

| Functions | |
| :--- | :--- |
| [`class_for`](#class_for) | the class the table holds a type in, by its one row the build meets |
| [`virtual_in`](#virtual_in) | a new virtual register of a class of width `w` (`mf.virtual`) |
| [`type_bits`](#type_bits) | the bits of a scalar or vector type, a vector's its lanes', 0 for any other and for a vector of lanes under a byte, as a mask of one bit a lane, which no register holds at that width |
| [`virtual`](#virtual) | a new virtual register for a value of a type |
| [`unextended`](#unextended) | whether every reader of the result of extension `d` reads only bits its operand holds (`mirl.transform.demand`), so none reads a bit the extension makes, as a shift left that drops them all |
| [`renamed`](#renamed) | the value whose register holds the result of instruction `at` as well, none where the result takes its own: the operand of an `inttoptr` or a `ptrtoint`, whose bits it is unchanged, where a register holds the two alike, and of an extension whose readers read none of the bits it makes (`unextended`), which the register then holds as anything |
| [`renames`](#renames) | whether instruction `at` makes no code since a register holds its result already (`renamed`) |
| [`named`](#named) | settle the register of the result of an instruction `renames` names, which a variable bound to it is read in |
| [`register`](#register) | the virtual register a value is held in, made when first asked for, the operand's for a `renamed` value |
| [`transfer_of`](#transfer_of) | how machine instruction `at` transfers control, or why it is undecided |
| [`made`](#made) | append an instruction to block `b` under the configuration state it runs under, stating `clobbered` at it when it is a call |
| [`put`](#put) | append an instruction to block `b` that runs under no configuration state and calls nothing (`made`) |
| [`imply`](#imply) | state the implicit locations gathered in `st.implied` on an instruction |
| [`note`](#note) | gather an implicit location of the instruction being made in `st.implied` |
| [`copy`](#copy) | append a copy of virtual register `source` into `dest` to block `b`, secret where the source is |
| [`slot_address`](#slot_address) | the alloca whose result `v` is, whose slot's address is formed again at each use |
| [`lay_table`](#lay_table) | a jump table at the end of block `b`: the machine blocks of the current root's edges after the first, in order |
| [`slot_for`](#slot_for) | the frame slot an alloca asks for: its type's size, in the space the target states for its frame slots, at its alignment, addressed since the alloca's result is its address, and public where the alloca states its local's type holds no secret |
| [`lookup`](#lookup) | the module's function the target's general dynamic thread-local access calls |
| [`cell`](#cell) | the module's global the target's indexed thread-local access reads the module's index from |
| [`places_of`](#places_of) | the places of an instruction in piece form, none for any other |
| [`stack_slot`](#stack_slot) | the slot a piece of a type takes at its stack place, in the caller's outgoing area or the callee's incoming one, addressed when the code takes its address, as a value laid whole there is read and written through it |
| [`apart`](#apart) | whether no fixed register of tail rule `r`, as the one it moves its callee's address into, shares storage with a register an argument of the placed call `d` travels in, which the jump still reads |

---

## Functions

### class_for

```mach
pub fun class_for(st: *State, ty: Type) res[Class, *Error]
```

the class the table holds a type in, by its one row the build meets

### virtual_in

```mach
pub fun virtual_in(st: *State, k: Class, secret: bool, w: mirl.machine.function.Width) res[u32, *Error]
```

a new virtual register of a class of width `w` (`mf.virtual`)

### type_bits

```mach
pub fun type_bits(st: *State, ty: Type) u64
```

the bits of a scalar or vector type, a vector's its lanes', 0 for any other and for a vector of lanes under a
byte, as a mask of one bit a lane, which no register holds at that width

### virtual

```mach
pub fun virtual(st: *State, ty: Type, secret: bool) res[u32, *Error]
```

a new virtual register for a value of a type

### unextended

```mach
pub fun unextended(st: *State, d: *InstructionData) bool
```

whether every reader of the result of extension `d` reads only bits its operand holds (`mirl.transform.demand`), so
none reads a bit the extension makes, as a shift left that drops them all

### renamed

```mach
pub fun renamed(st: *State, at: mirl.ir.id.Instruction) opt[mirl.ir.id.Value]
```

the value whose register holds the result of instruction `at` as well, none where the result takes its own: the
operand of an `inttoptr` or a `ptrtoint`, whose bits it is unchanged, where a register holds the two alike, and of an
extension whose readers read none of the bits it makes (`unextended`), which the register then holds as anything. an
operand formed where it is read, as a constant and a stack slot's address are, has no register to share. no code is
made for such an instruction, so an address computed as an integer and an extension a shift drops cost nothing

### renames

```mach
pub fun renames(st: *State, at: mirl.ir.id.Instruction) bool
```

whether instruction `at` makes no code since a register holds its result already (`renamed`)

### named

```mach
pub fun named(st: *State, at: mirl.ir.id.Instruction) err[*Error]
```

settle the register of the result of an instruction `renames` names, which a variable bound to it is read in

### register

```mach
pub fun register(st: *State, v: mirl.ir.id.Value) res[u32, *Error]
```

the virtual register a value is held in, made when first asked for, the operand's for a `renamed` value

### transfer_of

```mach
pub fun transfer_of(st: *State, at: Instruction) res[u8, *Error]
```

how machine instruction `at` transfers control, or why it is undecided

### made

```mach
pub fun made(st: *State, b: u32, op: mirl.machine.instruction.Opcode, operands: *Operand, count: u32, md: Metadata, declassifies: bool, state: opt[mirl.machine.vstate.State], clobbered: Slice[masc.core.register.Id]) res[Instruction, *Error]
```

append an instruction to block `b` under the configuration state it runs
under, stating `clobbered` at it when it is a call

### put

```mach
pub fun put(st: *State, b: u32, op: mirl.machine.instruction.Opcode, operands: *Operand, count: u32, md: Metadata) err[*Error]
```

append an instruction to block `b` that runs under no configuration state and calls nothing (`made`)

### imply

```mach
pub fun imply(st: *State, i: Instruction) err[*Error]
```

state the implicit locations gathered in `st.implied` on an instruction

### note

```mach
pub fun note(st: *State, at: Physical, write: bool) err[*Error]
```

gather an implicit location of the instruction being made in `st.implied`

### copy

```mach
pub fun copy(st: *State, b: u32, dest: u32, source: u32, md: Metadata) err[*Error]
```

append a copy of virtual register `source` into `dest` to block `b`, secret where the source is

### slot_address

```mach
pub fun slot_address(st: *State, v: mirl.ir.id.Value) opt[mirl.ir.id.Instruction]
```

the alloca whose result `v` is, whose slot's address is formed again at each use. no register then holds the address between two
uses, which across a call would be a register the function saves and restores

### lay_table

```mach
pub fun lay_table(st: *State, b: u32, md: Metadata) res[Instruction, *Error]
```

a jump table at the end of block `b`: the machine blocks of the current
root's edges after the first, in order

### slot_for

```mach
pub fun slot_for(st: *State, root: mirl.ir.id.Instruction) res[u32, *Error]
```

the frame slot an alloca asks for: its type's size, in the space the target
states for its frame slots, at its alignment, addressed since the alloca's
result is its address, and public where the alloca states its local's type
holds no secret. it is made once, however many operands name it

### lookup

```mach
pub fun lookup(st: *State) res[mirl.ir.id.Symbol, *Error]
```

the module's function the target's general dynamic thread-local access calls

### cell

```mach
pub fun cell(st: *State) res[mirl.ir.id.Symbol, *Error]
```

the module's global the target's indexed thread-local access reads the
module's index from

### places_of

```mach
pub fun places_of(d: *InstructionData) opt[Slice[Placed]]
```

the places of an instruction in piece form, none for any other

### stack_slot

```mach
pub fun stack_slot(st: *State, ty: Type, p: Placed, incoming: bool, addressed: bool) res[FrameSlot, *Error]
```

the slot a piece of a type takes at its stack place, in the caller's
outgoing area or the callee's incoming one, addressed when the code takes
its address, as a value laid whole there is read and written through it. a piece whose size scales has
its type's bytes per unit of the scale's multiplier, and a place whose offset
scales is its bytes per unit, so either makes the slot's scale that scale

### apart

```mach
pub fun apart(st: *State, r: *Rule, d: *InstructionData) bool
```

whether no fixed register of tail rule `r`, as the one it moves its callee's address into, shares storage with a
register an argument of the placed call `d` travels in, which the jump still reads

