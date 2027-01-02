[mirl](../README.md) / [target](README.md) / **capability**

# mirl.target.capability

the capability declarations a target states and the pipeline reads

every declaration's zero case is unstated, so a row left zeroed reads as
incomplete and never as an answer. a list that may rightly be empty sits
under a case of its own, so an empty list is a stated answer.

the handle kinds a target mints and the instruction sets its target ops name
are declared in `mirl.target.capability.handle` and
`mirl.target.capability.opset`, and whether a target states every declaration
is `mirl.target.capability.stated`'s answer

Source: [`src/target/capability.mach`](../../../src/target/capability.mach)

Uses types from [`mirl.ir.form`](../ir/form.md).

| Type | | |
| :--- | :--- | :--- |
| [`Registers`](#registers) | `tag` | where values live between the operations that make and read them |
| [`Control`](#control) | `tag` | whether control flow must be structured |
| [`Unreachable`](#unreachable) | `tag` | what the ir's `unreachable` is where the target runs it |
| [`Density`](#density) | `rec` | when a multi-way branch is dense enough to branch through a table: it tests at least `least` cases, and its cases are at least `fill` percent of the values from its least case to its greatest, so its table holds at most 100 / fill entries per case |
| [`Tables`](#tables) | `tag` | how a multi-way branch the target's free control lowers is taken |
| [`Logical`](#logical) | `rec` | what logical addressing lets a pointer be |
| [`Addressing`](#addressing) | `tag` | how memory is addressed |
| [`Displacement`](#displacement) | `tag` | how an access that names a base and a displacement in its own operand adds the two, which decides whether a pass may take a constant out of an address into its displacement where the base left may lie outside the address space |
| [`Functions`](#functions) | `tag` | what a function's address is, the value func.addr gives |
| [`Specialization`](#specialization) | `tag` | how a target holds a specialization constant, a value the consumer of a module sets before it runs |
| [`Values`](#values) | `tag` | whether every value carries its type into the output |
| [`Evaluation`](#evaluation) | `tag` | how operations take their operands |
| [`Bits`](#bits) | `tag` | a width in bits, or none where the target has no such width |
| [`Set`](#set) | `tag` | a list of widths in bits, or none where the target has none |
| [`Scalar`](#scalar) | `rec` | the size and alignment in bytes of a value in memory |
| [`Extent`](#extent) | `rec` | the size and alignment of a type |
| [`Pointer`](#pointer) | `tag` | how a pointer into an address space is held |
| [`Modelled`](#modelled) | `rec` | what a pointer is under one addressing model |
| [`AddressingModel`](#addressingmodel) | `rec` | an addressing model a build may state, as spir-v's OpMemoryModel names one |
| [`Models`](#models) | `tag` | the addressing models a build of the target may state |
| [`Rules`](#rules) | `tag` | the rules a space lays out the types in its memory by |
| [`Space`](#space) | `rec` | a pointer row: what a pointer into one address space is |
| [`Cost`](#cost) | `tag` | what a call costs that passes a pointer |
| [`Passing`](#passing) | `rec` | what a call's passing of a pointer into an address space costs, by what the pointer is, as SPIR-V's logical addressing passes a whole Function variable free, needs a capability for part of a Workgroup variable and refuses part of a Function variable |
| [`SlotSpace`](#slotspace) | `tag` | the address space a frame slot's pointer points into, which is the target's to state and not always the default space, as SPIR-V's is Function |
| [`Widths`](#widths) | `rec` | the widths of the machine |
| [`Carried`](#carried) | `rec` | an integer width a value holds only where the build meets a condition, as spir-v's 8-bit integers need Int8 |
| [`Carriers`](#carriers) | `tag` | the integer widths a value holds only under a condition |
| [`LaneType`](#lanetype) | `tag` | the type of one lane |
| [`Form`](#form) | `tag` | how operations on vectors of a lane type are carried out |
| [`Reach`](#reach) | `tag` | the bits of a unit's register a vector of one lane type fills at most |
| [`Lane`](#lane) | `rec` | one lane row of a vector unit |
| [`Counts`](#counts) | `tag` | the lane counts a vector may have |
| [`Length`](#length) | `tag` | how fixed-length vectors read a scaled unit |
| [`Scaled`](#scaled) | `rec` | a vector register width that scales with a quantity of masc's register file |
| [`Width`](#width) | `tag` | the bits of a vector unit's register |
| [`Operation`](#operation) | `rec` | an operation a vector unit computes over packed lanes, at one lane type |
| [`Operations`](#operations) | `tag` | the operations a unit computes over packed lanes, none where it computes none and every operation on what it holds is taken lane by lane |
| [`MaskFile`](#maskfile) | `rec` | a register class of their own a unit's masks live in, as avx-512's k registers and sve's predicate registers, apart from the unit's vectors |
| [`MaskPlace`](#maskplace) | `tag` | where a unit holds a vector of conditions |
| [`Masking`](#masking) | `rec` | how a unit holds a vector of conditions in registers |
| [`Masks`](#masks) | `tag` | how a unit holds a vector of conditions, a comparison's mask |
| [`Unit`](#unit) | `rec` | a vector unit |
| [`Vectors`](#vectors) | `tag` | the vector units a target holds vectors in, each under its condition, none where every vector is taken lane by lane |
| [`Condition`](#condition) | `tag` | what must hold for a declaration to apply to a build: a format to be held or an operation to be native |
| [`Native`](#native) | `rec` | a float operation a held format may lack, computed natively where its condition holds |
| [`Natives`](#natives) | `tag` | the operations of `OPTIONAL` a format computes natively, none where it has none of them |
| [`Constants`](#constants-1) | `tag` | how a constant of a format, or a vector constant of a unit, comes to be a value |
| [`Rounds`](#rounds) | `tag` | how a result of a held format that it does not hold exactly is rounded |
| [`Governed`](#governed) | `tag` | what a mode of a build says of the operations of a held format, in place of what the row of the format states |
| [`Mode`](#mode) | `rec` | one mode a build computes in a held format under, where its condition holds |
| [`Held`](#held) | `rec` | a number format the target computes in natively where its condition holds |
| [`Optional`](#optional) | `def` | the float operations a held format may lack a native form of |
| [`Shifts`](#shifts) | `tag` | how a shift treats a count at or past its operand's width |
| [`Truncation`](#truncation) | `tag` | what the conversion of a float to an integer the back end writes for `ftoi.s` and `ftoi.u` gives for a value past the integer's bounds or a nan |
| [`Formats`](#formats) | `tag` | the number formats a target computes in natively, each row under its condition, none where it computes in none and every float is expanded |
| [`Narrowing`](#narrowing) | `tag` | what narrowing a nan of a held wide format back to a narrow one gives |
| [`Helpers`](#helpers) | `tag` | the nan rule the soft helpers of a format follow |
| [`Kept`](#kept) | `tag` | where a value of a lowered format that no operation computes is kept, see `mirl.legal.half` |
| [`Ways`](#ways) | `tag` | the ways between a lowered format and a wider one an instruction converts |
| [`Conversion`](#conversion) | `rec` | a format a build converts a lowered one to and from by one instruction a way |
| [`Conversions`](#conversions) | `tag` | the formats a target converts a lowered format to and from by instructions, where the build holds the other format |
| [`Lowered`](#lowered) | `rec` | a format a target computes through mirl's lowering where the build holds no row of it, see `mirl.legal.half`: an operation widened through a held format where one admits it, and a soft helper on its encoding where none does |
| [`Lowerings`](#lowerings) | `tag` | the formats a target computes through lowering, none where it lowers none and a format no row holds is refused |
| [`Sign`](#sign) | `tag` | how a multiply reads its two operands |
| [`Part`](#part) | `tag` | which part of the product of two operands a multiply form gives |
| [`Product`](#product) | `rec` | one multiply form beyond the low half |
| [`Products`](#products) | `tag` | the multiply forms beyond the low half, none where the target has none |
| [`Computed`](#computed) | `rec` | a named form a target computes on scalars as one, at the widths it lists, which a pass that would rewrite the form's parts asks before it does, and which selection serves with a rule at each width (`mirl.machine.select.served`) |
| [`Forms`](#forms) | `tag` | the named forms a target computes on scalars, at most one row for each form, none where it computes each as its parts |
| [`Bitwise`](#bitwise) | `tag` | an operation on single bits, each held as 0 or 1 |
| [`Chaining`](#chaining) | `tag` | whether one branch or choice can test a second comparison under the flags of a first, as aarch64's ccmp does, so the and or the or of two comparisons computes neither's value none:  it cannot under: it can where the condition holds |
| [`Single`](#single) | `tag` | the operations on single bits a target selects as they stand, none where it selects none and every one is widened |
| [`Fault`](#fault) | `tag` | what a native division does with an operand the ir's division traps on |
| [`Long`](#long) | `rec` | the native division of a two-word dividend by a word divisor, giving the quotient and the remainder |
| [`LongDivision`](#longdivision) | `tag` | whether a target divides a two-word dividend by a word divisor |
| [`Division`](#division) | `rec` | the native integer division and remainder |
| [`Rotate`](#rotate) | `rec` | the native integer rotates, by a constant count and by a count in a register, each count taken modulo the width |
| [`AndNot`](#andnot) | `rec` | the one instruction for the and of a scalar with the complement of another, both in registers, `x & ~y` |
| [`Arithmetic`](#arithmetic) | `rec` | multiply, shift, rotate, and-not, byte swap, select, division, single bit operations and the truncation of a float to an integer |
| [`Instructed`](#instructed) | `rec` | a bulk instruction the shared routine of copies and fills takes in place of its loop for long lengths (mirl.legal.bulk), where the loop is the slower |
| [`Bulk`](#bulk) | `tag` | whether a target fills a run of bytes in one instruction |
| [`Ascending`](#ascending) | `rec` | the copy instruction a target takes for the long lengths of the shared routine's loop that run from the lowest byte up, where its rate does not hang on where the operands lie |
| [`Copy`](#copy) | `tag` | how a target copies a run of bytes, whose ranges may overlap |
| [`BulkMemory`](#bulkmemory) | `rec` | the bulk memory operations |
| [`Swap`](#swap) | `rec` | the compare and swap of a value of two words as one atomic access, which a compare and exchange wider than a word is legalised to |
| [`Paired`](#paired) | `tag` | whether a target swaps a value of two words atomically |
| [`Gated`](#gated) | `rec` | a condition a build must meet for something, and the refusal of a build that does not |
| [`Updates`](#updates) | `tag` | whether a target reads, modifies and writes a word or narrower atomically, as every atomic operation but a load, a store and a fence does |
| [`Atomics`](#atomics) | `rec` | the atomic accesses of a target |
| [`Offered`](#offered) | `tag` | whether a target does something, and where |
| [`Bytes`](#bytes) | `rec` | how a target takes an integer of 16, 32 or 64 bits from bytes in memory, which the coalescing of narrow loads reads (`mirl.opt.coalesce`) |
| [`Align`](#align) | `tag` | an alignment in bytes, or none where placement has no addresses |
| [`Fill`](#fill) | `tag` | the bytes that pad code between functions |
| [`Widened`](#widened) | `tag` | how a target places a global it defines past the global's own alignment, so that a vector access of it splits no line the widest unit the build meets loads in one |
| [`Code`](#code) | `rec` | placement of code and data |
| [`Honours`](#honours) | `tag` | whether a target honours one placement fact a function may state |
| [`Placed`](#placed) | `rec` | the placement facts a function may state, each honoured or not on its own, since a target may align an entry with no sections to place it in |
| [`Attaches`](#attaches) | `tag` | what an attribute attaches to |
| [`Attached`](#attached) | `rec` | what an entry's check reads |
| [`Violation`](#violation) | `rec` | a way an attribute breaks its entry's rule, a static row its family's schema declares, so a refusal is named by the row and never by its wording |
| [`Check`](#check) | `def` | the violation an attribute breaks its entry's rule by, none when it keeps it |
| [`Entry`](#entry) | `rec` | one attribute a family defines |
| [`Schema`](#schema) | `rec` | the attributes a target family defines |
| [`Attributes`](#attributes) | `tag` | the attributes a target accepts on its functions and globals |
| [`Assembly`](#assembly) | `tag` | whether a target's functions take a program's own assembly |
| [`Capabilities`](#capabilities) | `rec` | everything a target declares about generating code for it |
| [`Stored`](#stored) | `tag` | how values of one integer width or one number format are held in memory |
| [`IntegerLayout`](#integerlayout) | `rec` | the size and alignment of one integer width |
| [`FloatLayout`](#floatlayout) | `rec` | the size and alignment of one number format |
| [`VectorRegister`](#vectorregister) | `rec` | a vector register a vector's alignment may be fitted to |
| [`Fit`](#fit) | `rec` | the vector registers a vector's alignment is fitted to |
| [`Bounds`](#bounds) | `rec` | the widths a vector's alignment is fitted to on a target that holds vectors in no register, so it lays them out as a host that shares its memory does |
| [`VectorRule`](#vectorrule) | `tag` | how a vector is aligned in memory |
| [`Data`](#data) | `rec` | the facts data layout reads beyond the pointer widths |
| [`Error`](#error) | `tag` | why a declaration was not read under a build |
| [`Signs`](#signs) | `def` | the signs a multiply form reads its operands as |

| Functions | |
| :--- | :--- |
| [`space_row`](#space_row) | the row of address space `space`, none for a space the target has no row of |
| [`required`](#required) | the requirement a condition states, none for one met always or unstated |
| [`native`](#native-1) | the condition under which a held format computes an operation natively, none when it never does |
| [`states_format`](#states_format) | whether a target states a row for a format, whatever its condition |
| [`lowered`](#lowered-1) | a target's row of a lowered format, none where it states none |
| [`carried`](#carried-1) | the rule a widened operation gives: the held format's rule carried through the narrowing back |
| [`same_default`](#same_default) | whether two default nans are the same |
| [`same_priority`](#same_priority) | whether two priorities are the same |
| [`entry`](#entry-1) | the entry of a schema with a name, none when it defines none |
| [`computes`](#computes) | whether integer arithmetic runs natively at a width |
| [`wider`](#wider) | the narrowest width integer arithmetic runs at that is wider than a width, none when it runs at no wider width |
| [`wider_in`](#wider_in) | the narrowest width of a set wider than a width, none when it lists no wider width or is no list |
| [`widest`](#widest) | the widest width integer arithmetic runs at, which an integer wider than it is split into words of, none when it runs at none |
| [`register_bits`](#register_bits) | the width of the general register, 0 where the target states none |
| [`selects_bits`](#selects_bits) | whether a target selects a single bit operation on operands of a width as it stands, which it does only at the width of one bit and for an operation it declares |
| [`traps`](#traps) | whether the target's `unreachable` ends execution as the ir states, or is undefined behaviour, which a front end or a pass asks before it makes a test whose failure is an `unreachable` |
| [`admits`](#admits) | whether a condition holds under the context a build's selection opened, through masc's `state.admits` |
| [`least_bits`](#least_bits) | the least bits of a vector register width a build holds a fixed-length vector in, none where the width bounds no vector and zero where fixed-length vectors never split to it |
| [`widest_register`](#widest_register) | the bits of the widest vector register of a fit a build meets, none narrower than its narrowest |
| [`requirement_within`](#requirement_within) | whether every atom a requirement names is below `atoms`, the count of the catalog's extensions and its set's state values |
| [`condition_within`](#condition_within) | whether a condition names only atoms below `atoms`, which `always` does |
| [`model_of`](#model_of) | the addressing model a build states: the first of the target's models whose condition the build meets |
| [`formed`](#formed) | the row by which a target computes a named form at an integer width, none where it states no row of the form or its row lists no such width |
| [`same_sign`](#same_sign) | whether two signs are the same |
| [`runs_long`](#runs_long) | whether a target's division of a two-word dividend by a word divisor runs at a width, under the condition of its division |
| [`fault_of`](#fault_of) | what a target's division does with the operand a trap of the ir's division names: its fault for a zero divisor or a signed overflow, none for any other trap, which it states no fault for |
| [`long_fault_of`](#long_fault_of) | what a target's division of a two-word dividend does with the operand a trap of the ir's names: its fault for a zero divisor or a quotient that does not fit the word, none for any other trap |
| [`holds`](#holds) | whether a set of widths holds a width |
| [`computes_high`](#computes_high) | whether a target computes the high half of the product of two operands of a width in one instruction, the ir's high multiply: a form that gives the high half or the full product, read as the operands are |
| [`pairs_halves`](#pairs_halves) | whether a target gives both halves of the product of two operands of a width in two registers from one instruction: a form that gives the full product at the width of its registers |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPTIONAL` | `Optional` | `[12]Opcode{...}` | each operation of `Optional` |
| `SIGNS` | `Signs` | `[3]Sign{...}` | each sign a form may state |

## Types

### Registers

```mach
pub tag Registers: u8 {
    unstated;
    none;
    allocated;
    locals;
}
```

where values live between the operations that make and read them

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nowhere the pipeline assigns, as SPIR-V's ids |
| `allocated` |  | in registers the pipeline allocates |
| `locals` |  | in numbered locals the pipeline assigns by live range, as WebAssembly's |

### Control

```mach
pub tag Control: u8 {
    unstated;
    free;
    structured;
}
```

whether control flow must be structured

### Unreachable

```mach
pub tag Unreachable: u8 {
    unstated;
    traps;
    undefined;
}
```

what the ir's `unreachable` is where the target runs it

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | no row states it, a defect of the target |
| `traps` |  | it ends execution, as the ir states: a trap instruction or a runtime trap the program cannot continue past, as x86's `ud2`, aarch64's `udf`, risc-v's `unimp` and wasm's `unreachable` |
| `undefined` |  | it is undefined behaviour, as spir-v's `OpUnreachable`, whose execution the spir-v specification leaves undefined, so a test whose failure is one promises nothing |

### Density

```mach
pub rec Density {
    least: u32;
    fill:  u32;
}
```

when a multi-way branch is dense enough to branch through a table: it
tests at least `least` cases, and its cases are at least `fill` percent of
the values from its least case to its greatest, so its table holds at most
100 / fill entries per case

| Field | Type | |
| :--- | :--- | :--- |
| `least` | `u32` | the fewest cases a table serves, at least 1 |
| `fill` | `u32` | the least share of its span that is cases, a percent from 1 to 100 |

### Tables

```mach
pub tag Tables: u8 {
    unstated;
    none;
    dense: Density;
}
```

how a multi-way branch the target's free control lowers is taken

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | every one is a compare chain, as on a target with no table rules |
| `dense` | `Density` | one the density admits branches through a table of its targets, any other is a compare chain |

### Logical

```mach
pub rec Logical {
    variable: Condition;
}
```

what logical addressing lets a pointer be

| Field | Type | |
| :--- | :--- | :--- |
| `variable` | `Condition` | what must hold for a pointer to be variable: merged where paths join, selected, a call's result or held in memory, as SPIR-V's VariablePointers. where it does not hold, a pointer is the variable or access chain it was made as |

### Addressing

```mach
pub tag Addressing: u8 {
    unstated;
    physical;
    logical: Logical;
}
```

how memory is addressed

| Case | Payload | |
| :--- | :--- | :--- |
| `physical` |  | pointers are addresses, and memory can be reinterpreted |
| `logical` | `Logical` | memory is reached by access chains only, as SPIR-V's is |

### Displacement

```mach
pub tag Displacement: u8 {
    unstated;
    wraps;
    exact;
}
```

how an access that names a base and a displacement in its own operand adds the two, which decides whether a pass may
take a constant out of an address into its displacement where the base left may lie outside the address space

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | no row states it, a defect of the target |
| `wraps` |  | the sum is taken modulo the address's width, so the access reaches the address the whole sum names wherever its base lies, as on the register targets |
| `exact` |  | the sum is not reduced, so one past the address space faults, as a wasm memarg's effective address does, or the target names no displacement and states nothing of one, as spir-v |

### Functions

```mach
pub tag Functions: u8 {
    unstated;
    none;
    addresses;
    slots;
}
```

what a function's address is, the value func.addr gives

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | code has no function addresses, so no func.addr stands, and a call names the function it calls |
| `addresses` |  | a location as a data address is, of the pointer's width |
| `slots` |  | a slot of the indirect call table, a number space apart from memory, which only equality and an indirect call read |

### Specialization

```mach
pub tag Specialization: u8 {
    unstated;
    none;
    fold;
    native;
}
```

how a target holds a specialization constant, a value the consumer of a
module sets before it runs

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it holds none, so one is refused |
| `fold` |  | its consumer sets none, so each one is its default, folded before any other pass reads it |
| `native` |  | the module states each one to its consumer, as spir-v's OpSpecConstant |

### Values

```mach
pub tag Values: u8 {
    unstated;
    untyped;
    typed;
}
```

whether every value carries its type into the output

### Evaluation

```mach
pub tag Evaluation: u8 {
    unstated;
    register;
    stack;
}
```

how operations take their operands

| Case | Payload | |
| :--- | :--- | :--- |
| `register` |  | from named values, registers or ids |
| `stack` |  | from an operand stack, as WebAssembly does |

### Bits

```mach
pub tag Bits: u8 {
    unstated;
    none;
    bits: u32;
}
```

a width in bits, or none where the target has no such width

### Set

```mach
pub tag Set: u8 {
    unstated;
    none;
    widths: Slice[u32];
}
```

a list of widths in bits, or none where the target has none

### Scalar

```mach
pub rec Scalar {
    size:  u64;
    align: u64;
}
```

the size and alignment in bytes of a value in memory

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | bytes it occupies |
| `align` | `u64` | the alignment its address keeps, a power of two |

### Extent

```mach
pub rec Extent {
    size:  u64;
    align: u64;
}
```

the size and alignment of a type

| Field | Type | |
| :--- | :--- | :--- |
| `size` | `u64` | bytes it occupies, a multiple of its alignment except a vector of three lanes under std140 and std430, which takes three lanes and keeps the alignment of four |
| `align` | `u64` | the alignment its address keeps, a power of two |

### Pointer

```mach
pub tag Pointer: u8 {
    unstated;
    logical;
    physical: Scalar;
    architecture;
    modelled: Slice[Modelled];
}
```

how a pointer into an address space is held

| Case | Payload | |
| :--- | :--- | :--- |
| `logical` |  | the pointer has no representation in memory, as a SPIR-V pointer into a logical storage class |
| `physical` | `Scalar` | the pointer is an address of this size and alignment |
| `architecture` |  | the pointer is an address of the width mink's row of the target's architecture states for its default space, held at its size, which only space 0 names |
| `modelled` | `Slice[Modelled]` | the pointer is an address under the addressing models it lists, of the size and alignment each states, and has no representation in memory under any other model the build states |

### Modelled

```mach
pub rec Modelled {
    model:  *Choice;
    scalar: Scalar;
}
```

what a pointer is under one addressing model

| Field | Type | |
| :--- | :--- | :--- |
| `model` | `*Choice` | the model, one of the target's |
| `scalar` | `Scalar` | the size and alignment of the address it is under that model |

### AddressingModel

```mach
pub rec AddressingModel {
    model:     *Choice;
    condition: Condition;
}
```

an addressing model a build may state, as spir-v's OpMemoryModel names one

| Field | Type | |
| :--- | :--- | :--- |
| `model` | `*Choice` | mink's choice of it, the setting of the trait the module states it by, as spirv-addressing-model |
| `condition` | `Condition` | what the build's selection must meet for the build to state it |

### Models

```mach
pub tag Models: u8 {
    unstated;
    none;
    rows: Slice[AddressingModel];
}
```

the addressing models a build of the target may state

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | the target has no addressing model, and no space leaves its pointer to one |
| `rows` | `Slice[AddressingModel]` | each model under its condition, a build stating the first whose condition it meets. the last row's condition is always, so every build states one |

### Rules

```mach
pub tag Rules: u8 {
    unstated;
    c;
    apart;
}
```

the rules a space lays out the types in its memory by. vulkan's block rules
are no member: memory a host shares holds a record as the host lays it out,
so a target checks a layout against them (`mirl.target.layout.breaks`) and
never lays a type out by them

| Case | Payload | |
| :--- | :--- | :--- |
| `c` |  | the target's c rules: a scalar or vector at the alignment its row and the vector rule state, an aggregate at its strictest member's |
| `apart` |  | c's, but a union that states cases (`mirl.ir.type.table.Union`) places its members one after another as a structure does, for memory that is read only at the types it was written at, where one member could not be reached through another's bytes |

### Space

```mach
pub rec Space {
    space:   u32;
    pointer: Pointer;
    layout:  Rules;
    memory:  u32;
    passing: Passing;
    carries: bool;
}
```

a pointer row: what a pointer into one address space is

| Field | Type | |
| :--- | :--- | :--- |
| `space` | `u32` | the numbered address space a pointer type names |
| `pointer` | `Pointer` | how a pointer into it is held |
| `layout` | `Rules` | the rules the types in its memory are laid out by |
| `memory` | `u32` | the memory its pointers reach, a number the target chooses. two spaces that state different memories never hold one byte, so an address into one never aliases an address into the other, and two that state one memory may. a target that states none states one memory for all its spaces |
| `passing` | `Passing` | what a call's passing of a pointer into it costs |
| `carries` | `bool` | its memory is seen by nothing but the code that holds it, with no layout a host or another invocation reads, so a scalar of a width the build carries is held there whole in its carrier, as a value is (mirl.legal.narrow). a member of an aggregate keeps its width in the ir, and its back end holds it as it can |

### Cost

```mach
pub tag Cost: u8 {
    unstated;
    refused;
    free;
    needs: masc.core.requirement.Requirement;
}
```

what a call costs that passes a pointer

| Case | Payload | |
| :--- | :--- | :--- |
| `refused` |  | no call may pass it |
| `free` |  | a call passes it and the module states nothing for it |
| `needs` | `masc.core.requirement.Requirement` | a call passes it where the module meets the requirement, which the build's selection must hold |

### Passing

```mach
pub rec Passing {
    whole: Cost;
    part:  Cost;
}
```

what a call's passing of a pointer into an address space costs, by what the
pointer is, as SPIR-V's logical addressing passes a whole Function variable
free, needs a capability for part of a Workgroup variable and refuses part
of a Function variable. a pass that removes a call, as the inliner does,
removes only one whose every pointer is free, so no module is accepted,
refused or given a capability by whether the call stands

| Field | Type | |
| :--- | :--- | :--- |
| `whole` | `Cost` | a pointer to a whole object, a frame slot or a global's address at no offset, or a parameter of the caller's entry passed on |
| `part` | `Cost` | any other pointer: one formed from another, as part of an object, or one loaded, selected, merged or made in any other way |

### SlotSpace

```mach
pub tag SlotSpace: u8 {
    unstated;
    space: u32;
}
```

the address space a frame slot's pointer points into, which is the
target's to state and not always the default space, as SPIR-V's is Function

### Widths

```mach
pub rec Widths {
    pointers: Slice[Space];
    slots:    SlotSpace;
    models:   Models;
    register: Bits;
    alu:      Set;
    integers: Set;
    carried:  Carriers;
}
```

the widths of the machine

| Field | Type | |
| :--- | :--- | :--- |
| `pointers` | `Slice[Space]` | one row per address space the target has, and a pointer into a space with no row is refused |
| `slots` | `SlotSpace` | the address space of its frame slots, one of the spaces in pointers |
| `models` | `Models` | the addressing models a build may state, which decide what a modelled pointer is |
| `register` | `Bits` | the width of a general register or value slot, none where values have no register width |
| `alu` | `Set` | the widths integer arithmetic runs at natively. an integer wider than the widest is split into words of that width |
| `integers` | `Set` | the integer widths a value holds natively, none wider than the widest arithmetic width, since a wider one is split |
| `carried` | `Carriers` | the widths of integers a value holds only where the build meets a condition |

### Carried

```mach
pub rec Carried {
    width:     u32;
    condition: Condition;
}
```

an integer width a value holds only where the build meets a condition, as
spir-v's 8-bit integers need Int8. a build that does not meet it holds a
value of the width, its locals, parameters and results included, in the
narrowest arithmetic width above it, which computes it at its own width,
and keeps the width in memory alone (mirl.legal.narrow)

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u32` | the width, one of the integers and below every arithmetic width |
| `condition` | `Condition` | what the build must meet to hold it |

### Carriers

```mach
pub tag Carriers: u8 {
    unstated;
    none;
    rows: Slice[Carried];
}
```

the integer widths a value holds only under a condition

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | a build holds every width of the integers |
| `rows` | `Slice[Carried]` | each width under its condition, none twice |

### LaneType

```mach
pub tag LaneType: u8 {
    unstated;
    integer: u32;
    float:   *Format;
}
```

the type of one lane

### Form

```mach
pub tag Form: u8 {
    unstated;
    packed;
    scalar;
}
```

how operations on vectors of a lane type are carried out

| Case | Payload | |
| :--- | :--- | :--- |
| `packed` |  | by vector instructions over the whole vector |
| `scalar` |  | one lane at a time, by the scalar expansion |

### Reach

```mach
pub tag Reach: u8 {
    unstated;
    whole;
    bits: u32;
}
```

the bits of a unit's register a vector of one lane type fills at most

| Case | Payload | |
| :--- | :--- | :--- |
| `whole` |  | every bit of it, the least width the build holds for a scaled unit |
| `bits` | `u32` | at most these, fewer than the unit's width and a whole number of lanes, as avx-512f's bytes and words, which its 512 bit unit holds only up to 256 bits as the narrow operand of an extension, since only avx-512bw computes them in a zmm register. the unit holds no wider vector of the lane type, so one splits past it to a unit that does |

### Lane

```mach
pub rec Lane {
    lane:  LaneType;
    form:  Form;
    reach: Reach;
}
```

one lane row of a vector unit

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `LaneType` | the lane type |
| `form` | `Form` | how operations over it are carried out |
| `reach` | `Reach` | the bits of the unit's register a vector of it fills at most |

### Counts

```mach
pub tag Counts: u8 {
    unstated;
    any;
    listed: Slice[u32];
    bytes:  Slice[u32];
}
```

the lane counts a vector may have

| Case | Payload | |
| :--- | :--- | :--- |
| `any` |  | every count up to the vector width |
| `listed` | `Slice[u32]` | only these counts, as SPIR-V's two, three and four |
| `bytes` | `Slice[u32]` | only the counts whose lanes fill one of these byte sizes whole, as the 4, 8 and 16 bytes x86's vector loads and stores move |

### Length

```mach
pub tag Length: u8 {
    unstated;
    least;
    agnostic;
}
```

how fixed-length vectors read a scaled unit

| Case | Payload | |
| :--- | :--- | :--- |
| `least` |  | they split to the least width the build's selection leaves the quantity, as rvv's, whose vector length its zvl extensions bound from below |
| `agnostic` |  | they never split to it, and only a length-agnostic vectoriser reads it, as sve's, with fixed vectors going through neon |

### Scaled

```mach
pub rec Scaled {
    class:  *masc.core.register.Class;
    length: Length;
}
```

a vector register width that scales with a quantity of masc's register file

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `*masc.core.register.Class` | masc's register class of the unit, whose width masc states as a fixed part plus a part per unit of its slot's quantity |
| `length` | `Length` | how fixed-length vectors read it |

### Width

```mach
pub tag Width: u8 {
    unstated;
    none;
    fixed:  u32;
    scaled: Scaled;
}
```

the bits of a vector unit's register

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | vectors are values with no register width, as SPIR-V's |
| `fixed` | `u32` | a fixed width, as SSE2's 128 |
| `scaled` | `Scaled` | a width the implementation chooses within what the build allows |

### Operation

```mach
pub rec Operation {
    opcode:    Opcode;
    form:      mirl.ir.form.Form;
    lane:      LaneType;
    to:        LaneType;
    condition: Condition;
    packed:    u32;
    scalar:    u32;
}
```

an operation a vector unit computes over packed lanes, at one lane type

a lanewise operation, a reduction, a splat, a build, a shuffle, a lane
extract or insert is packed on a unit only where a row of the unit states
it, so an operation the unit has at some lane types alone, as sse2's
multiply of words and doublewords, states those, and one it has under an
extension states that extension's condition. what no row states is taken
lane by lane. a load, a store, a reinterpretation and a block parameter of a
vector the unit holds need no row, since holding it is having them. a row
states the operation for every value of its operands: what a value is, as a
shift's count being one in every lane, picks the instructions selection
emits and never whether the operation is packed. how the operands are made
is another matter: a row is keyed by its opcode and its named form
(`mirl.ir.form`), the opcode itself being the form `WHOLE`, so a form a
unit computes, as a splat, the build of one value in every lane, has a row
of its own, which a pass that makes the form asks for.

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | the operation, the root's opcode for a form |
| `form` | `mirl.ir.form.Form` | the named form it states, `WHOLE` for the opcode itself |
| `lane` | `LaneType` | the lane type of the vector it reads, the selected vector's for a select and the result's for a splat or a build |
| `to` | `LaneType` | the lane type a conversion gives, and lane for any other operation, a comparison's mask included |
| `condition` | `Condition` | what the build must meet for the packed form |
| `packed` | `u32` | the instructions a trip of a loop takes more for the operation in it, for any value of its operands: a constant selection makes or loads for it is counted, as it is made at each use, and a register copy is not. zero where it is one. a shuffle's lanes, and a slide's count, are immediates no one asking of the row knows, so its row counts the form for any of them, as an x86 shuffle of lanes from both operands is |
| `scalar` | `u32` | the instructions one lane of it takes as a scalar, counted the same way, a shift's bounding of its count included. zero where it is one, or has no scalar form, as a shuffle and an insert have none. neither length decides whether the operation is packed: an operation the source writes packed is packed whatever it takes, and a pass that forms a vector of scalars, the vectoriser and the packer, weighs its whole loop or tree by them (`mirl.target.vector.Price`) |

### Operations

```mach
pub tag Operations: u8 {
    unstated;
    none;
    rows: Slice[Operation];
}
```

the operations a unit computes over packed lanes, none where it computes
none and every operation on what it holds is taken lane by lane

### MaskFile

```mach
pub rec MaskFile {
    class: *masc.core.register.Class;
    width: Width;
}
```

a register class of their own a unit's masks live in, as avx-512's k
registers and sve's predicate registers, apart from the unit's vectors

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `*masc.core.register.Class` | the class, whose registers the allocator assigns a mask |
| `width` | `Width` | the bits of one of its registers a build's masks fill, fixed as avx-512f's 16 and avx-512bw's 64, or scaled with the class as sve's predicates are an eighth of its vector length |

### MaskPlace

```mach
pub tag MaskPlace: u8 {
    unstated;
    own;
    file: MaskFile;
}
```

where a unit holds a vector of conditions

| Case | Payload | |
| :--- | :--- | :--- |
| `own` |  | in its own vector registers, as rvv's masks are vector registers and spir-v's are vector values |
| `file` | `MaskFile` | in a register class of their own (`MaskFile`) |

### Masking

```mach
pub rec Masking {
    place: MaskPlace;
    bits:  u32;
}
```

how a unit holds a vector of conditions in registers

| Field | Type | |
| :--- | :--- | :--- |
| `place` | `MaskPlace` | where, its width the room a mask has: the unit's own where it holds masks in its vectors, the file's otherwise |
| `bits` | `u32` | the bits of that width each lane takes at least, 1 where a mask is one bit per lane as avx-512's, rvv's and sve's narrowest are, 8 where it is a byte per lane  a mask's lane count is one the unit admits for a vector of some lane type it lists, as a comparison's mask has its operands' count |

### Masks

```mach
pub tag Masks: u8 {
    unstated;
    none;
    held: Masking;
    widened;
}
```

how a unit holds a vector of conditions, a comparison's mask

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | in no register, so a vector of conditions is taken lane by lane and an operation reading or giving one is too |
| `held` | `Masking` | in registers (`Masking`) |
| `widened` |  | in no register of its own, as none, but a comparison whose mask has one reader, its sign extension to integer lanes as wide as the lanes compared, is computed packed with that reader as one operation where a row states the comparison, each lane all ones where it holds, as sse's and neon's compares give it and rvv's sequences of unmasked instructions make it |

### Unit

```mach
pub rec Unit {
    requires:   Condition;
    width:      Width;
    counts:     Counts;
    lanes:      Slice[Lane];
    operations: Operations;
    masks:      Masks;
    constants:  Constants;
    halves:     Offered;
}
```

a vector unit

| Field | Type | |
| :--- | :--- | :--- |
| `requires` | `Condition` | what the build must meet for the unit to hold vectors |
| `width` | `Width` | the bits of its vector register |
| `counts` | `Counts` | the lane counts a vector may have |
| `lanes` | `Slice[Lane]` | the lane types it operates on, the form and reach of each |
| `operations` | `Operations` | the operations it computes over packed lanes |
| `masks` | `Masks` | how it holds a vector of conditions |
| `constants` | `Constants` | how a vector constant it holds comes to be a value: made, as spir-v's OpConstantComposite, or loaded from read-only data |
| `halves` | `Offered` | where selection takes the low or the high half of a vector the unit holds, in order, into a vector of half its lanes of the same lane type that a unit holds, which no row of the unit states: a `vshuffle` of the vector with itself whose lanes are the half's, as avx's vextractf128 and avx2's vextracti128 take a ymm register's xmm halves, and puts two of them together in order, as vinsertf128 and vinserti128 do |

### Vectors

```mach
pub tag Vectors: u8 {
    unstated;
    none;
    units: Slice[Unit];
}
```

the vector units a target holds vectors in, each under its condition, none
where every vector is taken lane by lane. a vector splits to the widest unit the
build meets, see `mirl.target.vector`

### Condition

```mach
pub tag Condition: u8 {
    unstated;
    always;
    requires: masc.core.requirement.Requirement;
}
```

what must hold for a declaration to apply to a build: a format to be held
or an operation to be native

| Case | Payload | |
| :--- | :--- | :--- |
| `always` |  | nothing |
| `requires` | `masc.core.requirement.Requirement` | a requirement over the atoms of masc's catalog of the target's instruction set and its state axes, met where the build's context admits it, such as RISC-V's zfa, or x86-64's avx2, fma, bmi1 and bmi2 together as one alternative |

### Native

```mach
pub rec Native {
    opcode:    Opcode;
    condition: Condition;
}
```

a float operation a held format may lack, computed natively where its
condition holds

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | the operation, one of `OPTIONAL` |
| `condition` | `Condition` | what must hold for the native form |

### Natives

```mach
pub tag Natives: u8 {
    unstated;
    none;
    rows: Slice[Native];
}
```

the operations of `OPTIONAL` a format computes natively, none where it has
none of them

### Constants

```mach
pub tag Constants: u8 {
    unstated;
    made;
    loaded;
    zeroed;
}
```

how a constant of a format, or a vector constant of a unit, comes to be a
value

| Case | Payload | |
| :--- | :--- | :--- |
| `made` |  | instructions make it without reading memory, or it is a value of its own, as a spir-v constant |
| `loaded` |  | it is loaded from read-only data |
| `zeroed` |  | one every bit of which is zero is made, as neon's movi and rvv's vmv.v.i make it from an immediate, and any other is loaded |

### Rounds

```mach
pub tag Rounds: u8 {
    unstated;
    nearest;
    chosen;
}
```

how a result of a held format that it does not hold exactly is rounded

| Case | Payload | |
| :--- | :--- | :--- |
| `nearest` |  | to nearest with ties to even, as the ir states |
| `chosen` |  | in a direction the consumer of the module chooses, as vulkan leaves a correctly rounded operation and conversion with no rounding mode stated, so a conversion to it that may round is made on encodings instead (`mirl.legal.half`) |

### Governed

```mach
pub tag Governed: u8 {
    unstated;
    nans:    Nans;
    rounds:  Rounds;
    flushes: bool;
}
```

what a mode of a build says of the operations of a held format, in place of what the
row of the format states

| Case | Payload | |
| :--- | :--- | :--- |
| `nans` | `Nans` | the nan they return |
| `rounds` | `Rounds` | how a result the format does not hold exactly is rounded |
| `flushes` | `bool` | whether a subnormal one reads or gives may be zero |

### Mode

```mach
pub rec Mode {
    condition: Condition;
    governs:   Governed;
}
```

one mode a build computes in a held format under, where its condition holds. each
governs one property, whichever other modes hold

| Field | Type | |
| :--- | :--- | :--- |
| `condition` | `Condition` | what the build must select for the mode to be set |
| `governs` | `Governed` | what it says of the format's operations |

### Held

```mach
pub rec Held {
    format:    *Format;
    condition: Condition;
    nans:      Nans;
    natives:   Natives;
    constants: Constants;
    rounds:    Rounds;
    flushes:   bool;
    modes:     Slice[Mode];
    masks:     bool;
}
```

a number format the target computes in natively where its condition holds

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*Format` | the row of the number format table, as its constant there |
| `condition` | `Condition` | what the build must select for the target to compute in it |
| `nans` | `Nans` | the nan its operations return, where no mode governs it |
| `natives` | `Natives` | the operations of `OPTIONAL` it computes natively, and when. every other float operation on it is native |
| `constants` | `Constants` | how a constant of it comes to be in a register |
| `rounds` | `Rounds` | how a result it does not hold exactly is rounded, where no mode governs it |
| `flushes` | `bool` | whether a subnormal value of it an operation reads or gives may be zero, so a conversion to it that can give one, one from it (`mirl.legal.half`) and a sign operation of it (`mirl.legal.floats`) are made of integers instead, where no mode governs it |
| `modes` | `Slice[Mode]` | the modes a build may set for it, no two of one property, read through `mirl.target.basis.nans_of`, `rounds_of` and `flushes_of`. none where omitted |
| `masks` | `bool` | whether a select of it by a comparison of two values of it is computed in its registers, as by the mask the comparison leaves there, where `natives` holds no select by any condition |

### Optional

```mach
pub def Optional: [12]Opcode
```

the float operations a held format may lack a native form of. a target's
natives state which it has, and the float legalisation stands in for the
rest from operations every held format has, or the helpers legalisation
calls a helper for them

### Shifts

```mach
pub tag Shifts: u8 {
    unstated;
    wraps: Slice[u32];
    undefined;
    saturates;
}
```

how a shift treats a count at or past its operand's width

| Case | Payload | |
| :--- | :--- | :--- |
| `wraps` | `Slice[u32]` | the count is taken modulo the width, at each width listed, and any other width bounds its count first |
| `undefined` |  | the result is not defined, so every shift bounds its count |
| `saturates` |  | a shift by the width or more gives zero, or the sign fill for an arithmetic right shift, as the ir states, so no shift needs its count bounded |

### Truncation

```mach
pub tag Truncation: u8 {
    unstated;
    saturates;
    undefined;
}
```

what the conversion of a float to an integer the back end writes for
`ftoi.s` and `ftoi.u` gives for a value past the integer's bounds or a nan

| Case | Payload | |
| :--- | :--- | :--- |
| `saturates` |  | the bound past which the value lies, and zero for a nan, as the ir states, whether one instruction or the sequence selection makes gives it, so no conversion needs its operand bounded |
| `undefined` |  | a result that is not defined, so every conversion is handed only a value within the bounds, and the bound or zero is chosen for any other |

### Formats

```mach
pub tag Formats: u8 {
    unstated;
    none;
    held: Slice[Held];
}
```

the number formats a target computes in natively, each row under its
condition, none where it computes in none and every float is expanded. a
format may have several rows, as RISC-V's binary32 under f and under zfinx,
whose conditions the target's check holds disjoint

### Narrowing

```mach
pub tag Narrowing: u8 {
    unstated;
    kept;
    canonical;
}
```

what narrowing a nan of a held wide format back to a narrow one gives

| Case | Payload | |
| :--- | :--- | :--- |
| `kept` |  | the nan quieted, its sign and the top of its payload kept. a nan operand widened exactly and propagated narrows back to itself quieted, and a default nan with no payload to the narrow default of its sign, so the wide format's rule carries through unchanged |
| `canonical` |  | the narrow format's canonical nan, whatever the wide nan |

### Helpers

```mach
pub tag Helpers: u8 {
    unstated;
    none;
    rule: Nans;
}
```

the nan rule the soft helpers of a format follow

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | no build of the target computes the format by helpers, as x86-64's binary16, which binary32 and binary64 always widen, so a lowering that would call one is refused |
| `rule` | `Nans` | the rule every nan a helper gives follows, which the delivery fills the helpers' nan in from. the helpers give one nan for every nan result, so the rule is canonical or unspecified |

### Kept

```mach
pub tag Kept: u8 {
    unstated;
    format;
    encoding;
}
```

where a value of a lowered format that no operation computes is kept, see
`mirl.legal.half`

| Case | Payload | |
| :--- | :--- | :--- |
| `format` |  | as the format at a function's boundaries, where the convention's rule for the format places it, and in a stack slot, as a register target keeps binary16 and bfloat16 |
| `encoding` |  | as its encoding there too, so the format is left only in memory, as spir-v keeps binary16 where the build holds no Float16, under which an OpTypeFloat 16 is no value and is reached in memory a host shares through a width-only conversion alone, and as it keeps bfloat16 on every build |

### Ways

```mach
pub tag Ways: u8 {
    unstated;
    both;
    narrowing;
}
```

the ways between a lowered format and a wider one an instruction converts

| Case | Payload | |
| :--- | :--- | :--- |
| `both` |  | the widening and the narrowing, one instruction each |
| `narrowing` |  | the narrowing alone, as aarch64's bfcvt, where the widening is no shorter as an instruction than on the encoding or has none |

### Conversion

```mach
pub rec Conversion {
    format:    *Format;
    ways:      Ways;
    condition: Condition;
}
```

a format a build converts a lowered one to and from by one instruction a way

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*Format` | the other format, a row of the number format table, as its constant there. it holds every value of the lowered one |
| `ways` | `Ways` | the ways an instruction converts, the rest left on the encodings |
| `condition` | `Condition` | when the target has the instructions |

### Conversions

```mach
pub tag Conversions: u8 {
    unstated;
    none;
    rows: Slice[Conversion];
}
```

the formats a target converts a lowered format to and from by instructions,
where the build holds the other format. an instruction widens exactly and
narrows with one rounding to nearest, ties to even, subnormals kept, in every
environment the target's rows run a thread in. a nan it gives follows the other format's nan rule as
any conversion's does: the canonical nan where the rule is that, and
otherwise the nan it reads quieted, its sign and the top of its payload kept

### Lowered

```mach
pub rec Lowered {
    format:      *Format;
    widened:     Narrowing;
    helpers:     Helpers;
    kept:        Kept;
    conversions: Conversions;
}
```

a format a target computes through mirl's lowering where the build holds no
row of it, see `mirl.legal.half`: an operation widened through a held format
where one admits it, and a soft helper on its encoding where none does. the
nan it gives is read through mirl.target.basis.nans

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*Format` | the row of the number format table, as its constant there |
| `widened` | `Narrowing` | what the narrowing back from the held format does to a nan, so a widened operation returns that format's rule carried through it |
| `helpers` | `Helpers` | the rule the soft helpers' nans follow |
| `kept` | `Kept` | where a value of it no operation computes is kept |
| `conversions` | `Conversions` | the formats instructions convert it to and from, none where it is kept as its encoding, which no instruction reads as a float |

### Lowerings

```mach
pub tag Lowerings: u8 {
    unstated;
    none;
    rows: Slice[Lowered];
}
```

the formats a target computes through lowering, none where it lowers none
and a format no row holds is refused. a target that lowers states a row for
every format it does not hold under an unconditional row

### Sign

```mach
pub tag Sign: u8 {
    unstated;
    signed;
    unsigned;
    mixed;
}
```

how a multiply reads its two operands

| Case | Payload | |
| :--- | :--- | :--- |
| `signed` |  | both as signed |
| `unsigned` |  | both as unsigned |
| `mixed` |  | one as signed and the other as unsigned, in either order |

### Part

```mach
pub tag Part: u8 {
    unstated;
    high;
    full;
}
```

which part of the product of two operands a multiply form gives

| Case | Payload | |
| :--- | :--- | :--- |
| `high` |  | the upper half, the bits of the exact product from the operand width up |
| `full` |  | the whole product at twice the operand width, in a register pair or a register of that width. the upper half of it is read out of the pair without another multiply, so a full form also states the high half |

### Product

```mach
pub rec Product {
    part:  Part;
    sign:  Sign;
    width: u32;
}
```

one multiply form beyond the low half

| Field | Type | |
| :--- | :--- | :--- |
| `part` | `Part` | which part of the product it gives |
| `sign` | `Sign` | how it reads its operands |
| `width` | `u32` | the width in bits of its operands |

### Products

```mach
pub tag Products: u8 {
    unstated;
    none;
    forms: Slice[Product];
}
```

the multiply forms beyond the low half, none where the target has none

### Computed

```mach
pub rec Computed {
    form:      mirl.ir.form.Form;
    widths:    Set;
    condition: Condition;
}
```

a named form a target computes on scalars as one, at the widths it lists,
which a pass that would rewrite the form's parts asks before it does, and
which selection serves with a rule at each width (`mirl.machine.select.served`)

| Field | Type | |
| :--- | :--- | :--- |
| `form` | `mirl.ir.form.Form` | the form, never `WHOLE` |
| `widths` | `Set` | the integer widths of the root's first result it is computed at |
| `condition` | `Condition` | what must hold for it |

### Forms

```mach
pub tag Forms: u8 {
    unstated;
    none;
    rows: Slice[Computed];
}
```

the named forms a target computes on scalars, at most one row for each form,
none where it computes each as its parts

### Bitwise

```mach
pub tag Bitwise: u8 {
    unstated;
    both;
    either;
    differ;
    compare;
}
```

an operation on single bits, each held as 0 or 1

| Case | Payload | |
| :--- | :--- | :--- |
| `both` |  | the bitwise and |
| `either` |  | the bitwise or |
| `differ` |  | the bitwise exclusive or |
| `compare` |  | a comparison that reads its operands as unsigned, equality included |

### Chaining

```mach
pub tag Chaining: u8 {
    unstated;
    none;
    under: Condition;
}
```

whether one branch or choice can test a second comparison under the flags of a first, as aarch64's ccmp does, so
the and or the or of two comparisons computes neither's value
none:  it cannot
under: it can where the condition holds

### Single

```mach
pub tag Single: u8 {
    unstated;
    none;
    operations: Slice[Bitwise];
}
```

the operations on single bits a target selects as they stand, none where it
selects none and every one is widened

### Fault

```mach
pub tag Fault: u8 {
    unstated;
    traps;
    quiet;
}
```

what a native division does with an operand the ir's division traps on

| Case | Payload | |
| :--- | :--- | :--- |
| `traps` |  | it traps, as the ir's division does |
| `quiet` |  | it gives some result and goes on, so the zero divisor and the signed overflow are tested before it |

### Long

```mach
pub rec Long {
    widths:  Slice[u32];
    zero:    Fault;
    exceeds: Fault;
}
```

the native division of a two-word dividend by a word divisor, giving the
quotient and the remainder

| Field | Type | |
| :--- | :--- | :--- |
| `widths` | `Slice[u32]` | the word widths it runs at |
| `zero` | `Fault` | what a division by zero does |
| `exceeds` | `Fault` | what a division whose quotient does not fit the word does |

### LongDivision

```mach
pub tag LongDivision: u8 {
    unstated;
    none;
    native: Long;
}
```

whether a target divides a two-word dividend by a word divisor

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it has no such instruction, and the helpers legalisation lowers the ir's |
| `native` | `Long` | one instruction does it at the widths it states |

### Division

```mach
pub rec Division {
    widths:    Set;
    condition: Condition;
    zero:      Fault;
    overflow:  Fault;
    long:      LongDivision;
}
```

the native integer division and remainder

| Field | Type | |
| :--- | :--- | :--- |
| `widths` | `Set` | the widths they run at, none where the target has none and a helper divides |
| `condition` | `Condition` | what must hold for them, and the division of a two-word dividend, to run at those widths |
| `zero` | `Fault` | what a division by zero does |
| `overflow` | `Fault` | what a signed division of the least value by minus one does |
| `long` | `LongDivision` | the division of a two-word dividend by a word divisor |

### Rotate

```mach
pub rec Rotate {
    widths:    Set;
    condition: Condition;
}
```

the native integer rotates, by a constant count and by a count in a register, each count taken modulo the width

| Field | Type | |
| :--- | :--- | :--- |
| `widths` | `Set` | the widths they run at, none where the target has none and a rotate is two shifts and an or |
| `condition` | `Condition` | what must hold for them to run at those widths |

### AndNot

```mach
pub rec AndNot {
    widths:    Set;
    condition: Condition;
}
```

the one instruction for the and of a scalar with the complement of another, both in registers, `x & ~y`. a vector
unit's is a rule of its selection alone, since no rewrite of a packed value depends on it

| Field | Type | |
| :--- | :--- | :--- |
| `widths` | `Set` | the widths it runs at, none where the target has none and it is a complement and an and |
| `condition` | `Condition` | what must hold for it to run at those widths |

### Arithmetic

```mach
pub rec Arithmetic {
    multiply:   Set;
    multiplied: Condition;
    products:   Products;
    paired:     Set;
    shifts:     Shifts;
    rotate:     Rotate;
    and_not:    AndNot;
    swap:       Set;
    select:     Condition;
    truncation: Truncation;
    chained:    Chaining;
    single:     Single;
    division:   Division;
}
```

multiply, shift, rotate, and-not, byte swap, select, division, single bit operations and the truncation of a float to
an integer

| Field | Type | |
| :--- | :--- | :--- |
| `multiply` | `Set` | the widths with a native multiply giving the low half |
| `multiplied` | `Condition` | what must hold for the multiply and the products to be native |
| `products` | `Products` | the multiply forms giving more than the low half, one row for each width and sign |
| `paired` | `Set` | the word widths a sum and a difference of two words run at with the carry between them kept in the machine's flags (`add.words`, `sub.words`), none where a carry is a value |
| `shifts` | `Shifts` | the shift count rule |
| `rotate` | `Rotate` | the native rotates |
| `and_not` | `AndNot` | the and of a value with another's complement in one instruction |
| `swap` | `Set` | the widths a byte swap is computed at, none where it is computed at the arithmetic's |
| `select` | `Condition` | what must hold for an instruction to choose between two integers, or two pointers, by a condition. where it does not, a select is a blend of the two through a mask of the condition, which if-conversion does not put in a branch's place (`mirl.opt.ifconvert.choice`) |
| `truncation` | `Truncation` | the rule of a float past an integer's bounds |
| `chained` | `Chaining` | whether a second comparison is tested under the flags of a first, which if-conversion joins two branches for (`mirl.opt.ifconvert.chain`) |
| `single` | `Single` | the operations on single bits selected without widening |
| `division` | `Division` | the native division |

### Instructed

```mach
pub rec Instructed {
    floor: u64;
    unit:  u32;
}
```

a bulk instruction the shared routine of copies and fills takes in place of its loop for long lengths
(mirl.legal.bulk), where the loop is the slower

| Field | Type | |
| :--- | :--- | :--- |
| `floor` | `u64` | the least length it is taken for, below which the instruction's startup costs more than the loop's trips |
| `unit` | `u32` | the widest byte vector, in bytes, of a build that takes it. a build that moves wider units loops at every length, as its loop outruns the instruction |

### Bulk

```mach
pub tag Bulk: u8 {
    unstated;
    none;
    native: Condition;
    long:   Instructed;
}
```

whether a target fills a run of bytes in one instruction

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it has no such instruction, and a loop or a helper does it |
| `native` | `Condition` | one instruction does it whatever the length, which selection emits, where the build meets its condition |
| `long` | `Instructed` | one instruction does it for any length, which the shared routine's loop stands aside for past its floor (`Instructed`) |

### Ascending

```mach
pub rec Ascending {
    taken:  Instructed;
    period: u64;
    band:   u64;
}
```

the copy instruction a target takes for the long lengths of the shared
routine's loop that run from the lowest byte up, where its rate does not
hang on where the operands lie

| Field | Type | |
| :--- | :--- | :--- |
| `taken` | `Instructed` | the lengths and builds that take it |
| `period` | `u64` | the span the instruction's rate repeats over in the distance from the source up to the destination, a power of two |
| `band` | `u64` | the least distance, modulo the period, at which it runs at its rate. below it, but above none, it runs many times slower, so the loop moves the copy there |

### Copy

```mach
pub tag Copy: u8 {
    unstated;
    none;
    whole:     Condition;
    ascending: Ascending;
}
```

how a target copies a run of bytes, whose ranges may overlap

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it has no such instruction, and a loop or a helper does it |
| `whole` | `Condition` | one instruction does it whatever the ranges are, which selection emits, where the build meets its condition |
| `ascending` | `Ascending` | one instruction copies from the lowest byte up, which the shared routine's loop stands aside for past its floor where the copy ascends and its operands lie a distance apart the instruction runs at its rate for (`Ascending`) |

### BulkMemory

```mach
pub rec BulkMemory {
    copy:  Copy;
    fill:  Bulk;
    moves: u32;
}
```

the bulk memory operations

| Field | Type | |
| :--- | :--- | :--- |
| `copy` | `Copy` | a copy of a run of bytes |
| `fill` | `Bulk` | a fill of a run of bytes with one byte |
| `moves` | `u32` | the most accesses a copy or fill of a length the compiler knows is made of in its place. past it the copy or fill is a loop, which the shared routine holds where the build moves by overlapping units |

### Swap

```mach
pub rec Swap {
    condition: Condition;
    refusal:   str;
}
```

the compare and swap of a value of two words as one atomic access, which a
compare and exchange wider than a word is legalised to

| Field | Type | |
| :--- | :--- | :--- |
| `condition` | `Condition` | what the build must meet for selection to emit it |
| `refusal` | `str` | the wide legalisation's reason for refusing one on a build that does not meet the condition, naming what it lacks |

### Paired

```mach
pub tag Paired: u8 {
    unstated;
    none;
    native: Swap;
}
```

whether a target swaps a value of two words atomically

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it does not, and a compare and exchange wider than a word is refused |
| `native` | `Swap` | where its condition holds, as a pair of registers an instruction compares and swaps or a loop over an exclusive pair |

### Gated

```mach
pub rec Gated {
    condition: Condition;
    refusal:   str;
}
```

a condition a build must meet for something, and the refusal of a build that
does not

| Field | Type | |
| :--- | :--- | :--- |
| `condition` | `Condition` | what the build must meet |
| `refusal` | `str` | the reason for refusing on a build that does not meet it, naming what it lacks |

### Updates

```mach
pub tag Updates: u8 {
    unstated;
    native;
    under: Gated;
}
```

whether a target reads, modifies and writes a word or narrower atomically, as
every atomic operation but a load, a store and a fence does

| Case | Payload | |
| :--- | :--- | :--- |
| `native` |  | every build does |
| `under` | `Gated` | a build does where it meets the condition, and the atomics legalisation refuses one elsewhere (`mirl.legal.atomics`) |

### Atomics

```mach
pub rec Atomics {
    updates: Updates;
    paired:  Paired;
}
```

the atomic accesses of a target

| Field | Type | |
| :--- | :--- | :--- |
| `updates` | `Updates` | the read, modify and write of a word or narrower |
| `paired` | `Paired` | the compare and swap of two words |

### Offered

```mach
pub tag Offered: u8 {
    unstated;
    none;
    under: Condition;
}
```

whether a target does something, and where

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it never does |
| `under` | `Condition` | it does where the build meets the condition |

### Bytes

```mach
pub rec Bytes {
    unaligned: Offered;
    swap:      Offered;
}
```

how a target takes an integer of 16, 32 or 64 bits from bytes in memory, which
the coalescing of narrow loads reads (`mirl.opt.coalesce`)

| Field | Type | |
| :--- | :--- | :--- |
| `unaligned` | `Offered` | whether its hardware loads such an integer at any byte address as one access, never a fault and never a trap a system's handler carries out in its place. the target's address model must carry out a misaligned access as well (`Target.misaligned`), which a freestanding aarch64 row, whose MMU is off, does not |
| `swap` | `Offered` | whether one instruction reverses the bytes of such an integer |

### Align

```mach
pub tag Align: u8 {
    unstated;
    none;
    bytes: u64;
}
```

an alignment in bytes, or none where placement has no addresses

### Fill

```mach
pub tag Fill: u8 {
    unstated;
    none;
    pattern: Slice[u8];
}
```

the bytes that pad code between functions

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | code is not padded, as in an indexed format |
| `pattern` | `Slice[u8]` | the bytes repeated into padding |

### Widened

```mach
pub tag Widened: u8 {
    unstated;
    none;
    least: u64;
}
```

how a target places a global it defines past the global's own alignment, so that a vector access of it splits
no line the widest unit the build meets loads in one. this is a choice of the definition, never of the abi, so a
declaration of the global assumes only the global's own alignment

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | each global is placed at its own alignment |
| `least` | `u64` | a global of at least this many bytes is placed at the bytes of the widest unit the build meets (`mirl.target.vector.widest`), no more than the greatest power of two its size holds, where that is past its own alignment. a literal (`mirl.ir.global.GlobalData.literal`), a global placed in a section it states and a thread-local one keep their own |

### Code

```mach
pub rec Code {
    function: Align;
    text:     Align;
    fill:     Fill;
    globals:  Widened;
}
```

placement of code and data

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Align` | the alignment of a function's entry |
| `text` | `Align` | the alignment of a code section |
| `fill` | `Fill` | the code fill |
| `globals` | `Widened` | how a global is placed past its own alignment  a data section is aligned by what it holds, each global at its alignment |

### Honours

```mach
pub tag Honours: u8 {
    unstated;
    none;
    honoured;
}
```

whether a target honours one placement fact a function may state

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it does not, so a function stating the fact is refused |
| `honoured` |  | emission places the function as the fact states |

### Placed

```mach
pub rec Placed {
    section:   Honours;
    alignment: Honours;
}
```

the placement facts a function may state, each honoured or not on its own,
since a target may align an entry with no sections to place it in. no
format spec states these, they are mirl-defined

| Field | Type | |
| :--- | :--- | :--- |
| `section` | `Honours` | a section its code is placed in |
| `alignment` | `Honours` | an alignment of its entry |

### Attaches

```mach
pub tag Attaches: u8 {
    function;
    global;
}
```

what an attribute attaches to

### Attached

```mach
pub rec Attached {
    datum:  Datum;
    symbol: Slice[Attribute];
    caps:   *Capabilities;
    module: *Module;
}
```

what an entry's check reads

| Field | Type | |
| :--- | :--- | :--- |
| `datum` | `Datum` | the attribute's datum, of its entry's kind |
| `symbol` | `Slice[Attribute]` | every attribute attached to the same function or global, itself among them |
| `caps` | `*Capabilities` | the declarations of the target the module names |
| `module` | `*Module` | the module, whose constants are well formed, so a datum that names one of its specialization constants is held to it |

### Violation

```mach
pub rec Violation {
    name: str;
    what: str;
}
```

a way an attribute breaks its entry's rule, a static row its family's
schema declares, so a refusal is named by the row and never by its wording

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its short name |
| `what` | `str` | what the attribute breaks |

### Check

```mach
pub def Check: fun(*Attached) opt[*Violation]
```

the violation an attribute breaks its entry's rule by, none when it keeps it

### Entry

```mach
pub rec Entry {
    name:     str;
    datum:    Kind;
    attaches: Attaches;
    check:    Check;
}
```

one attribute a family defines

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name within the family, such as `stage` |
| `datum` | `Kind` | the kind of datum it states |
| `attaches` | `Attaches` | what it attaches to |
| `check` | `Check` | the rule its datum keeps, read beside the symbol's other attributes |

### Schema

```mach
pub rec Schema {
    family:  str;
    entries: Slice[Entry];
}
```

the attributes a target family defines

| Field | Type | |
| :--- | :--- | :--- |
| `family` | `str` | the family's name, the word its attributes are spelled with |
| `entries` | `Slice[Entry]` | its attributes, sorted by name with no name twice |

### Attributes

```mach
pub tag Attributes: u8 {
    unstated;
    none;
    schema: *Schema;
}
```

the attributes a target accepts on its functions and globals

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it accepts no attribute |
| `schema` | `*Schema` | those its family's schema defines |

### Assembly

```mach
pub tag Assembly: u8 {
    none;
    inline;
}
```

whether a target's functions take a program's own assembly

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | they take none, as a target written only in the ir's own operations, whose consumer reads no instruction of a program's choosing, so an `asm` block is refused where it is written, whether or not masc can assemble the instruction set's text |
| `inline` |  | they take assembly text the instruction set's assembler reads |

### Capabilities

```mach
pub rec Capabilities {
    registers:      Registers;
    control:        Control;
    unreachable:    Unreachable;
    tables:         Tables;
    addressing:     Addressing;
    displacement:   Displacement;
    functions:      Functions;
    specialization: Specialization;
    values:         Values;
    evaluation:     Evaluation;
    widths:         Widths;
    vectors:        Vectors;
    formats:        Formats;
    lowered:        Lowerings;
    arithmetic:     Arithmetic;
    forms:          Forms;
    bulk:           BulkMemory;
    atomics:        Atomics;
    bytes:          Bytes;
    code:           Code;
    placed:         Placed;
    attributes:     Attributes;
    ops:            Ops;
    handles:        Handles;
    assembly:       Assembly;
}
```

everything a target declares about generating code for it

### Stored

```mach
pub tag Stored: u8 {
    unstated;
    scalar:  Scalar;
    defined: Scalar;
}
```

how values of one integer width or one number format are held in memory

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | no row states it |
| `scalar` | `Scalar` | the size and alignment the data model of the target's convention states for it |
| `defined` | `Scalar` | a size and alignment mirl defines where that data model states none. no spec states it, so a spec that later states the width or format replaces the one row that holds it |

### IntegerLayout

```mach
pub rec IntegerLayout {
    width:  u32;
    stored: Stored;
}
```

the size and alignment of one integer width

| Field | Type | |
| :--- | :--- | :--- |
| `width` | `u32` | the width in bits, one of the type table's legal widths |
| `stored` | `Stored` | how a value of that width is held in memory |

### FloatLayout

```mach
pub rec FloatLayout {
    format: *Format;
    stored: Stored;
}
```

the size and alignment of one number format

| Field | Type | |
| :--- | :--- | :--- |
| `format` | `*Format` | the row of the number format table, as its constant there |
| `stored` | `Stored` | how a value in that format is held in memory |

### VectorRegister

```mach
pub rec VectorRegister {
    requires: Condition;
    width:    Width;
}
```

a vector register a vector's alignment may be fitted to

| Field | Type | |
| :--- | :--- | :--- |
| `requires` | `Condition` | what the build must meet for the register to hold vectors, as x86-64's avx for its 256 bit ymm |
| `width` | `Width` | its bits. a scaled width fits at the least the build's selection leaves it, and one fixed-length vectors never split to fits none |

### Fit

```mach
pub rec Fit {
    narrow:    u32;
    registers: Slice[VectorRegister];
}
```

the vector registers a vector's alignment is fitted to

| Field | Type | |
| :--- | :--- | :--- |
| `narrow` | `u32` | bits of the narrowest vector register, which every build holds |
| `registers` | `Slice[VectorRegister]` | the vector registers, each under its condition. a vector fits to the widest of those the build meets |

### Bounds

```mach
pub rec Bounds {
    narrow: u32;
    widest: u32;
}
```

the widths a vector's alignment is fitted to on a target that holds
vectors in no register, so it lays them out as a host that shares its
memory does

| Field | Type | |
| :--- | :--- | :--- |
| `narrow` | `u32` | bits of the narrowest vector aligned past its element |
| `widest` | `u32` | bits of the most a vector is aligned to |

### VectorRule

```mach
pub tag VectorRule: u8 {
    unstated;
    element;
    register: Fit;
    bounded:  Bounds;
}
```

how a vector is aligned in memory

| Case | Payload | |
| :--- | :--- | :--- |
| `element` |  | to its element |
| `register` | `Fit` | a vector at least as wide as the narrowest register aligns to the widest register it fills of those the build meets, and a narrower one to its element |
| `bounded` | `Bounds` | as `register`, from fixed widths in place of registers |

### Data

```mach
pub rec Data {
    integers: Slice[IntegerLayout];
    floats:   Slice[FloatLayout];
    vectors:  VectorRule;
}
```

the facts data layout reads beyond the pointer widths

| Field | Type | |
| :--- | :--- | :--- |
| `integers` | `Slice[IntegerLayout]` | one row per legal integer width |
| `floats` | `Slice[FloatLayout]` | one row per row of the number format table |
| `vectors` | `VectorRule` | the vector alignment rule |

### Error

```mach
pub tag Error: u8 {
    unstated;
    scaled;
}
```

why a declaration was not read under a build

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | it is unstated, or names an atom past the context's catalog and state values |
| `scaled` |  | a scaled width was read with no build, or names a slot the build's selection binds no quantity to |

### Signs

```mach
pub def Signs: [3]Sign
```

the signs a multiply form reads its operands as

## Functions

### space_row

```mach
pub fun space_row(c: *Capabilities, space: u32) opt[*Space]
```

the row of address space `space`, none for a space the target has no row of

### required

```mach
pub fun required(c: Condition) masc.core.requirement.Requirement
```

the requirement a condition states, none for one met always or unstated

### native

```mach
pub fun native(h: *Held, op: Opcode) opt[Condition]
```

the condition under which a held format computes an operation natively,
none when it never does

### states_format

```mach
pub fun states_format(c: *Capabilities, f: Format) bool
```

whether a target states a row for a format, whatever its condition. a format
may have several rows, each under a condition no build meets with another's,
and the one a build computes in is read through mirl.target.basis.held

### lowered

```mach
pub fun lowered(c: *Capabilities, f: Format) opt[*Lowered]
```

a target's row of a lowered format, none where it states none

### carried

```mach
pub fun carried(wide: Nans, n: Narrowing) Nans
```

the rule a widened operation gives: the held format's rule carried through
the narrowing back. a kept narrowing carries every rule unchanged, and a
canonical one makes every nan the canonical one

### same_default

```mach
pub fun same_default(a: Default, b: Default) bool
```

whether two default nans are the same

### same_priority

```mach
pub fun same_priority(a: Priority, b: Priority) bool
```

whether two priorities are the same

### entry

```mach
pub fun entry(s: *Schema, name: View) opt[*Entry]
```

the entry of a schema with a name, none when it defines none

### computes

```mach
pub fun computes(c: *Capabilities, width: u32) bool
```

whether integer arithmetic runs natively at a width

### wider

```mach
pub fun wider(c: *Capabilities, width: u32) opt[u32]
```

the narrowest width integer arithmetic runs at that is wider than a width,
none when it runs at no wider width

| Parameter | |
| :--- | :--- |
| `c` | the declarations |
| `width` | the width in bits |
| **returns** | the width, whether or not arithmetic runs at width itself |

### wider_in

```mach
pub fun wider_in(s: Set, width: u32) opt[u32]
```

the narrowest width of a set wider than a width, none when it lists no wider
width or is no list

### widest

```mach
pub fun widest(c: *Capabilities) opt[u32]
```

the widest width integer arithmetic runs at, which an integer wider than it
is split into words of, none when it runs at none

### register_bits

```mach
pub fun register_bits(c: *Capabilities) u32
```

the width of the general register, 0 where the target states none

### selects_bits

```mach
pub fun selects_bits(c: *Capabilities, op: Bitwise, width: u32) bool
```

whether a target selects a single bit operation on operands of a width as it
stands, which it does only at the width of one bit and for an operation it
declares

| Parameter | |
| :--- | :--- |
| `c` | the declarations |
| `op` | the operation |
| `width` | the operand width in bits |

### traps

```mach
pub fun traps(c: *Capabilities) res[bool, Error]
```

whether the target's `unreachable` ends execution as the ir states, or is
undefined behaviour, which a front end or a pass asks before it makes a test
whose failure is an `unreachable`

| Parameter | |
| :--- | :--- |
| `c` | the target's declarations |
| **returns** | whether it ends execution, or unstated where the target states neither |

### admits

```mach
pub fun admits(ctx: opt[*masc.core.state.Context], c: Condition) res[bool, Error]
```

whether a condition holds under the context a build's selection opened,
through masc's `state.admits`

| Parameter | |
| :--- | :--- |
| `ctx` | the context, none when the build has none, where only an unconditional condition holds |
| `c` | the condition |
| **returns** | whether it holds, or why it could not be read |

### least_bits

```mach
pub fun least_bits(ctx: opt[*masc.core.state.Context], w: Width) res[opt[u64], Error]
```

the least bits of a vector register width a build holds a fixed-length
vector in, none where the width bounds no vector and zero where
fixed-length vectors never split to it

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `w` | the width |
| **returns** | the bits, or why they could not be read |

### widest_register

```mach
pub fun widest_register(ctx: opt[*masc.core.state.Context], f: Fit) res[u64, Error]
```

the bits of the widest vector register of a fit a build meets, none
narrower than its narrowest

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `f` | the fit |
| **returns** | the bits, or why a register's condition or width could not be read |

### requirement_within

```mach
pub fun requirement_within(r: masc.core.requirement.Requirement, atoms: u32) bool
```

whether every atom a requirement names is below `atoms`, the count of the
catalog's extensions and its set's state values

### condition_within

```mach
pub fun condition_within(c: Condition, atoms: u32) bool
```

whether a condition names only atoms below `atoms`, which `always` does

### model_of

```mach
pub fun model_of(ctx: opt[*masc.core.state.Context], m: Models) res[opt[*AddressingModel], Error]
```

the addressing model a build states: the first of the target's models whose
condition the build meets

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none, where only an unconditional model is met |
| `m` | the target's models |
| **returns** | the model, none where the target states none, or why a condition could not be read |

### formed

```mach
pub fun formed(c: *Capabilities, f: mirl.ir.form.Form, width: u32) opt[*Computed]
```

the row by which a target computes a named form at an integer width, none
where it states no row of the form or its row lists no such width

| Parameter | |
| :--- | :--- |
| `c` | the declarations |
| `f` | the form |
| `width` | the width of the root's first result |

### same_sign

```mach
pub fun same_sign(a: Sign, b: Sign) bool
```

whether two signs are the same

### runs_long

```mach
pub fun runs_long(d: *Division, width: u32) bool
```

whether a target's division of a two-word dividend by a word divisor runs
at a width, under the condition of its division

### fault_of

```mach
pub fun fault_of(d: *Division, trap: Trap) opt[Fault]
```

what a target's division does with the operand a trap of the ir's division
names: its fault for a zero divisor or a signed overflow, none for any other
trap, which it states no fault for

### long_fault_of

```mach
pub fun long_fault_of(l: *Long, trap: Trap) opt[Fault]
```

what a target's division of a two-word dividend does with the operand a
trap of the ir's names: its fault for a zero divisor or a quotient that does
not fit the word, none for any other trap

### holds

```mach
pub fun holds(s: Set, width: u32) bool
```

whether a set of widths holds a width

### computes_high

```mach
pub fun computes_high(a: *Arithmetic, width: u32, sign: Sign) bool
```

whether a target computes the high half of the product of two operands of a
width in one instruction, the ir's high multiply: a form that gives the high
half or the full product, read as the operands are

| Parameter | |
| :--- | :--- |
| `a` | the arithmetic declarations |
| `width` | the operand width in bits |
| `sign` | how the operands are read |

### pairs_halves

```mach
pub fun pairs_halves(c: *Capabilities, width: u32, sign: Sign) bool
```

whether a target gives both halves of the product of two operands of a width in two registers from one instruction: a
form that gives the full product at the width of its registers

| Parameter | |
| :--- | :--- |
| `c` | the capabilities |
| `width` | the operand width in bits |
| `sign` | how the operands are read |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `Admits` | `tag` | [`mirl.target.capability.handle.Admits`](capability/handle.md#admits) | the public paths of the handle kinds and op sets, which dependents name |
| `Apart` | `rec` | [`mirl.target.capability.handle.Apart`](capability/handle.md#apart) | a word a handle a kind composes over may not hold from a version on |
| `Binding` | `tag` | [`mirl.target.capability.handle.Binding`](capability/handle.md#binding) | the binding a handle of a kind is declared through: none for a value the program makes and holds in its own variables, a storage resource the shader reads and writes directly, or one it samples or fetches |
| `Composed` | `tag` | [`mirl.target.capability.handle.Composed`](capability/handle.md#composed) | what the handle a kind composes over must hold |
| `Composing` | `rec` | [`mirl.target.capability.handle.Composing`](capability/handle.md#composing) | a composing kind's typed operand, the word the handle it names holds, and the words it may not hold from a version |
| `HandlePart` | `tag` | [`mirl.target.capability.handle.HandlePart`](capability/handle.md#handlepart) | one operand of a handle kind, by its position |
| `Holding` | `rec` | [`mirl.target.capability.handle.Holding`](capability/handle.md#holding) | a word operand of a handle holding one value, by its position |
| `Minted` | `rec` | [`mirl.target.capability.handle.Minted`](capability/handle.md#minted) | a handle kind a family mints |
| `Number` | `rec` | [`mirl.target.capability.handle.Number`](capability/handle.md#number) | the number a texel of a handle is: a float or an integer of either signedness, of a width, and how many components the handle stores |
| `Numbered` | `rec` | [`mirl.target.capability.handle.Numbered`](capability/handle.md#numbered) | how a handle's texel type answers to the word operand naming the number its texels are, as an image's format does |
| `Texels` | `tag` | [`mirl.target.capability.handle.Texels`](capability/handle.md#texels) | whether a kind's texel type answers to a word operand |
| `Tie` | `rec` | [`mirl.target.capability.handle.Tie`](capability/handle.md#tie) | word operands a handle of a kind holds only together: where the word `when` names holds its value, each word of `then` holds its own |
| `Words` | `rec` | [`mirl.target.capability.handle.Words`](capability/handle.md#words) | the word operands of a handle as its kind's rules read them, the value of operand i at i and 0 where operand i is a type |
| `attachment` | `fun` | [`mirl.target.capability.handle.attachment`](capability/handle.md#attachment-1) | whether a handle of kind `m` with the word operands `words`, the value of operand i at i, reads an attachment |
| `minted` | `fun` | [`mirl.target.capability.handle.minted`](capability/handle.md#minted-1) | the handle kind a target mints with a name, none when it mints none |
| `storage` | `fun` | [`mirl.target.capability.handle.storage`](capability/handle.md#storage) | whether a handle of kind `m` with the word operands `words`, the value of operand i at i, is a storage resource |
| `valued` | `fun` | [`mirl.target.capability.handle.valued`](capability/handle.md#valued) | whether a handle of kind `m` is a value, which a variable, a parameter and a result hold and no descriptor binds |
| `words_of` | `fun` | [`mirl.target.capability.handle.words_of`](capability/handle.md#words_of) | the word operands of `h` |
| `Catalog` | `rec` | [`mirl.target.capability.opset.Catalog`](capability/opset.md#catalog) | the instruction sets a target's catalog holds, each a run of masc's rows |
| `Declaration` | `tag` | [`mirl.target.capability.opset.Declaration`](capability/opset.md#declaration) | what a front end declares of a target op of a row, so the passes keep all the row does |
| `Kinded` | `tag` | [`mirl.target.capability.opset.Kinded`](capability/opset.md#kinded) | what a value is that masc's rows of a set number a kind of id for |
| `Known` | `rec` | [`mirl.target.capability.opset.Known`](capability/opset.md#known) | an op of an own set the ir knows: one its forms write or one that is structure |
| `OVER_ANY` | `val` | [`mirl.target.capability.opset.OVER_ANY`](capability/opset.md#constants) | any values |
| `OVER_FLOAT` | `val` | [`mirl.target.capability.opset.OVER_FLOAT`](capability/opset.md#constants) | floats |
| `OVER_INTEGER` | `val` | [`mirl.target.capability.opset.OVER_INTEGER`](capability/opset.md#constants) | integers |
| `OVER_LOGICAL` | `val` | [`mirl.target.capability.opset.OVER_LOGICAL`](capability/opset.md#constants) | pointers of logical addressing |
| `OVER_PHYSICAL` | `val` | [`mirl.target.capability.opset.OVER_PHYSICAL`](capability/opset.md#constants) | pointers that are addresses |
| `OVER_TRUTH` | `val` | [`mirl.target.capability.opset.OVER_TRUTH`](capability/opset.md#constants) | truth values |
| `OpSet` | `rec` | [`mirl.target.capability.opset.OpSet`](capability/opset.md#opset) | one instruction set of a target's catalog, whose ops are rows of masc's set for the target's architecture |
| `Ops` | `tag` | [`mirl.target.capability.opset.Ops`](capability/opset.md#ops) | the instruction sets a target op may name on a target |
| `Over` | `def` | [`mirl.target.capability.opset.Over`](capability/opset.md#over) | the values an ir form of an op is over, which tells apart two ops one form writes, as `and` over integers is OpBitwiseAnd and over truth values OpLogicalAnd |
| `STRUCTURE_CONSTANT` | `val` | [`mirl.target.capability.opset.STRUCTURE_CONSTANT`](capability/opset.md#constants) | a constant |
| `STRUCTURE_CONTROL` | `val` | [`mirl.target.capability.opset.STRUCTURE_CONTROL`](capability/opset.md#constants) | control flow |
| `STRUCTURE_DEBUG` | `val` | [`mirl.target.capability.opset.STRUCTURE_DEBUG`](capability/opset.md#constants) | debug information |
| `STRUCTURE_DECLARATION` | `val` | [`mirl.target.capability.opset.STRUCTURE_DECLARATION`](capability/opset.md#constants) | a declaration of the module |
| `STRUCTURE_DECORATION` | `val` | [`mirl.target.capability.opset.STRUCTURE_DECORATION`](capability/opset.md#constants) | a decoration |
| `STRUCTURE_ENTRY` | `val` | [`mirl.target.capability.opset.STRUCTURE_ENTRY`](capability/opset.md#constants) | an entry point or its mode |
| `STRUCTURE_FUNCTION` | `val` | [`mirl.target.capability.opset.STRUCTURE_FUNCTION`](capability/opset.md#constants) | a function |
| `STRUCTURE_SPECIALIZATION` | `val` | [`mirl.target.capability.opset.STRUCTURE_SPECIALIZATION`](capability/opset.md#constants) | a specialization constant |
| `STRUCTURE_TYPE` | `val` | [`mirl.target.capability.opset.STRUCTURE_TYPE`](capability/opset.md#constants) | a type |
| `STRUCTURE_VARIABLE` | `val` | [`mirl.target.capability.opset.STRUCTURE_VARIABLE`](capability/opset.md#constants) | a variable |
| `Standing` | `tag` | [`mirl.target.capability.opset.Standing`](capability/opset.md#standing) | what an op of an own set is to the ir |
| `Structure` | `def` | [`mirl.target.capability.opset.Structure`](capability/opset.md#structure) | what part of a module's structure an op is, being no instruction of a body |
| `handle_of` | `fun` | [`mirl.target.capability.opset.handle_of`](capability/opset.md#handle_of) | what a value is that a byte of a set's rows numbers, none where the set names none for it |
| `known` | `fun` | [`mirl.target.capability.opset.known`](capability/opset.md#known-1) | what the ir knows an op of a set as, none where it has no form for it and it is no structure, or the set is not an own set |
| `op_row` | `fun` | [`mirl.target.capability.opset.op_row`](capability/opset.md#op_row) | the row of masc's set an op of an instruction set is, none when the set has no such op |
| `op_set` | `fun` | [`mirl.target.capability.opset.op_set`](capability/opset.md#op_set) | the instruction set of a catalog with a name, none when it holds none |
| `row_declaration` | `fun` | [`mirl.target.capability.opset.row_declaration`](capability/opset.md#row_declaration) | what a front end declares of a target op of an op's row |
| `row_reads` | `fun` | [`mirl.target.capability.opset.row_reads`](capability/opset.md#row_reads) | whether an op's row reads memory, as its effect's accesses state, the fact a target op of the row declares as its op's reads |
| `row_value` | `fun` | [`mirl.target.capability.opset.row_value`](capability/opset.md#row_value) | whether an op's row may stand as a `target.op`, a target op of no memory that the passes move, merge and remove as any pure operation: its set states it a value (masc's `effect.Purity`), a function of its operands' values alone that does nothing else |
| `row_writes` | `fun` | [`mirl.target.capability.opset.row_writes`](capability/opset.md#row_writes) | whether an op's row writes memory, as its effect's accesses state, the fact a target op of the row declares as its op's writes |
| `supplies` | `fun` | [`mirl.target.capability.opset.supplies`](capability/opset.md#supplies) | how many leading operands of an op's row the target supplies itself: the extended form's count, or the operands the row's values name for an own one |

