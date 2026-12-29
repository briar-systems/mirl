[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **match**

# mirl.machine.select.match

what a rule matched, read by the engine and by a rule's hooks

a match names the ir instructions a pattern covered, in the function body
the engine is selecting. the facts of an operand, its value, its type and
the constant it is, are read here and nowhere else, so a hook never repeats
how the engine reads them.

Source: [`src/machine/select/match.mach`](../../../../src/machine/select/match.mach)

Uses types from [`mirl.ir.function`](../../ir/function.md), [`mirl.ir.id`](../../ir/id.md), [`mirl.ir.module`](../../ir/module.md), [`mirl.ir.opcode.row`](../../ir/opcode/row.md), [`mirl.ir.opcode.rule`](../../ir/opcode/rule.md), [`mirl.ir.type.table`](../../ir/type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a read of a match was refused |
| [`Lanes`](#lanes) | `rec` | the shape of a vector: how many lanes it has and the bits of each |

| Functions | |
| :--- | :--- |
| [`instruction`](#instruction) | the ir instruction a node matched |
| [`value`](#value) | the data of a value |
| [`position`](#position) | the operand of the instruction node `s.node` matched that the pattern states as its operand `s.index`: the first two of a node that matched the other way round are swapped back |
| [`operand`](#operand) | operand `s.index` of node `s.node`, as the pattern states it (`position`) |
| [`result`](#result) | result `s.index` of node `s.node` |
| [`bounded`](#bounded) | whether the instruction a node matched carries the count-bounded mark, which says its shift count is below the operand's width |
| [`ascending`](#ascending) | whether the instruction a node matched carries the ascending mark, which says its copy may run from its lowest byte up |
| [`indexed`](#indexed) | whether the root holds a case list of 0 to its count less one, one case per edge after the first, so the edge after the first that case k takes is entry k of a table of those edges |
| [`ordering`](#ordering) | the ordering the instruction a node matched states: the join of every ordering immediate it holds, none when it holds none |
| [`ordered`](#ordered) | whether an opcode's row states an ordering immediate, which `ordering` joins |
| [`shuffle`](#shuffle) | the shuffle the instruction a node matched is, none where it is none |
| [`takes_order`](#takes_order) | whether a rule takes the shuffle a match's root is (`mirl.machine.select.rule.Rule.order`), true for a rule that states no order |
| [`constant`](#constant) | the constant a value is, none for any other value |
| [`callee_address`](#callee_address) | whether the callee of a call, the first operand of the root, is the address of a symbol, the constant a direct call reaches by name |
| [`through_cell`](#through_cell) | whether a call reaches the symbol its callee is the address of only through the cell the loader fills with its address as it loads the image, the global offset table's, and never by a branch to it |
| [`zero_built`](#zero_built) | whether the constant a materialisation rule builds is zero in every bit, as a vector a target makes by an instruction of an immediate zero |
| [`address`](#address) | the address a value is at link time: an address constant, or the result of a row that forms the address of the function its immediate names, none for any other value |
| [`built`](#built) | the value a rule builds: the constant a materialisation rule builds, or the first result of the root of any other |
| [`offset`](#offset) | how far the address a materialisation rule builds lies past its symbol, none for any other rule or a constant that is no address |
| [`bits`](#bits) | the bits of a number of at most 64 bits, an integer's sign extended from its width and a float's as they are, none for any other value |
| [`constant_bits`](#constant_bits) | the bits of the constant a value is (`bits`), none for a value that is no constant or whose read is refused |
| [`operand_bits`](#operand_bits) | the bits of the constant operand `s` is (`operand`, `constant_bits`), none for a slot that holds no constant |
| [`operand_is`](#operand_is) | whether operand `s` is the constant `c` |
| [`integer_width`](#integer_width) | the bits of an integer type a value has, zero for a value of any other type |
| [`operand_width`](#operand_width) | the `integer_width` of operand `s`, zero where the slot holds none |
| [`result_width`](#result_width) | the `integer_width` of result `s`, zero where the slot holds none |
| [`lane_count`](#lane_count) | the lanes of a vector value, zero for none and for a value of any other type |
| [`lanes`](#lanes-1) | the lanes of a vector value of integers or floats, both zero for none and for any other value |
| [`vector_bits`](#vector_bits) | the bits the `lanes` of a vector value hold between them |
| [`lane_index`](#lane_index) | the lane the root's lane immediate names, none where it states none |
| [`reach_of`](#reach_of) | how the target's address model reaches a symbol, none for a target with no model |
| [`reached`](#reached) | how the target's address model reaches the address a rule builds (`built`), the constant of a materialisation or the function's address of a func.addr, none for a value that is no address or a target with no model |
| [`thread_access`](#thread_access) | how a thread-local variable a rule builds the address of is reached (`reached`), none for any other value |
| [`clean`](#clean) | whether a value is a condition every register target keeps 0 or 1 in its whole register: a scalar comparison's result, which each table's comparison rules make so, the flag of an overflow-checked operation, which each table's rule writes the same way, a load of an i1, a byte the ir holds to 0 or 1 that every table loads extended through the whole register, the zero extension of such a value, or the parameter of a block with one edge into it whose argument is one |
| [`clean_operand`](#clean_operand) | a guard hook: operand 0 of node 0 is a clean condition, so its zero extension is the value as it stands |
| [`shape`](#shape) | the shape of the type of a value |
| [`reads`](#reads) | whether operand 0 of an instruction is an integer of `bits` bits, as a node that states what it reads asks |
| [`formed`](#formed) | whether the address of access `mt.nodes[0]`, read at its operand 0, takes address form `f`, the instruction each node of the form after its first matched filled into `mt`, for an emitter that has no rules and asks a form of each access itself, as wasm's of each load and store |

---

## Types

### Error

```mach
pub tag Error: u8 {
    module: mirl.ir.module.Error;
    types:  mirl.ir.type.table.Error;
}
```

why a read of a match was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `module` | `mirl.ir.module.Error` | the module refused a read |
| `types` | `mirl.ir.type.table.Error` | the type table refused a read |

### Lanes

```mach
pub rec Lanes {
    count: u32;
    bits:  u32;
}
```

the shape of a vector: how many lanes it has and the bits of each

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | the lanes |
| `bits` | `u32` | the bits of one lane |

## Functions

### instruction

```mach
pub fun instruction(mt: *Match, node: u8) *InstructionData
```

the ir instruction a node matched

### value

```mach
pub fun value(mt: *Match, v: mirl.ir.id.Value) *ValueData
```

the data of a value

### position

```mach
pub fun position(mt: *Match, s: Slot) u32
```

the operand of the instruction node `s.node` matched that the pattern states as its operand
`s.index`: the first two of a node that matched the other way round are swapped back

### operand

```mach
pub fun operand(mt: *Match, s: Slot) opt[mirl.ir.id.Value]
```

operand `s.index` of node `s.node`, as the pattern states it (`position`)

### result

```mach
pub fun result(mt: *Match, s: Slot) opt[mirl.ir.id.Value]
```

result `s.index` of node `s.node`

### bounded

```mach
pub fun bounded(mt: *Match, node: u8) bool
```

whether the instruction a node matched carries the count-bounded mark, which
says its shift count is below the operand's width

### ascending

```mach
pub fun ascending(mt: *Match, node: u8) bool
```

whether the instruction a node matched carries the ascending mark, which
says its copy may run from its lowest byte up

### indexed

```mach
pub fun indexed(mt: *Match) bool
```

whether the root holds a case list of 0 to its count less one, one case
per edge after the first, so the edge after the first that case k takes is
entry k of a table of those edges

### ordering

```mach
pub fun ordering(mt: *Match, node: u8) opt[mirl.ir.opcode.rule.Ordering]
```

the ordering the instruction a node matched states: the join of every
ordering immediate it holds, none when it holds none

### ordered

```mach
pub fun ordered(op: mirl.ir.opcode.row.Opcode) bool
```

whether an opcode's row states an ordering immediate, which `ordering` joins

### shuffle

```mach
pub fun shuffle(mt: *Match, node: u8) opt[Shuffle]
```

the shuffle the instruction a node matched is, none where it is none

### takes_order

```mach
pub fun takes_order(r: *Rule, mt: *Match) bool
```

whether a rule takes the shuffle a match's root is (`mirl.machine.select.rule.Rule.order`), true for a rule that
states no order

### constant

```mach
pub fun constant(mt: *Match, v: mirl.ir.id.Value) res[opt[ConstantData], Error]
```

the constant a value is, none for any other value

### callee_address

```mach
pub fun callee_address(mt: *Match) bool
```

whether the callee of a call, the first operand of the root, is the address of a symbol, the constant a direct call
reaches by name. any other callee, a value or a constant that is no address as the null pointer, is called through
a register

### through_cell

```mach
pub fun through_cell(mt: *Match) bool
```

whether a call reaches the symbol its callee is the address of only through the cell the loader fills with its address
as it loads the image, the global offset table's, and never by a branch to it

a branch to a symbol another image may define goes through the linker's procedure linkage table, which a loader may
bind on the first call by a routine that keeps what the platform's own convention relies on and nothing more. that is
as good as a direct call unless the call's convention relies on more (`convention.outside`)

### zero_built

```mach
pub fun zero_built(mt: *Match) bool
```

whether the constant a materialisation rule builds is zero in every bit, as a vector a target makes by an
instruction of an immediate zero

### address

```mach
pub fun address(mt: *Match, v: mirl.ir.id.Value) res[opt[Address], Error]
```

the address a value is at link time: an address constant, or the result of
a row that forms the address of the function its immediate names, none for
any other value

### built

```mach
pub fun built(mt: *Match) opt[mirl.ir.id.Value]
```

the value a rule builds: the constant a materialisation rule builds, or the
first result of the root of any other

### offset

```mach
pub fun offset(mt: *Match) res[opt[i64], Error]
```

how far the address a materialisation rule builds lies past its symbol,
none for any other rule or a constant that is no address

### bits

```mach
pub fun bits(mt: *Match, v: mirl.ir.id.Value) res[opt[i64], Error]
```

the bits of a number of at most 64 bits, an integer's sign extended from
its width and a float's as they are, none for any other value

### constant_bits

```mach
pub fun constant_bits(mt: *Match, v: mirl.ir.id.Value) opt[i64]
```

the bits of the constant a value is (`bits`), none for a value that is no constant or whose read is refused

### operand_bits

```mach
pub fun operand_bits(mt: *Match, s: Slot) opt[i64]
```

the bits of the constant operand `s` is (`operand`, `constant_bits`), none for a slot that holds no constant

### operand_is

```mach
pub fun operand_is(mt: *Match, s: Slot, c: i64) bool
```

whether operand `s` is the constant `c`

### integer_width

```mach
pub fun integer_width(mt: *Match, v: mirl.ir.id.Value) u32
```

the bits of an integer type a value has, zero for a value of any other type

### operand_width

```mach
pub fun operand_width(mt: *Match, s: Slot) u32
```

the `integer_width` of operand `s`, zero where the slot holds none

### result_width

```mach
pub fun result_width(mt: *Match, s: Slot) u32
```

the `integer_width` of result `s`, zero where the slot holds none

### lane_count

```mach
pub fun lane_count(mt: *Match, v: opt[mirl.ir.id.Value]) u32
```

the lanes of a vector value, zero for none and for a value of any other type

### lanes

```mach
pub fun lanes(mt: *Match, v: opt[mirl.ir.id.Value]) Lanes
```

the lanes of a vector value of integers or floats, both zero for none and for any other value

### vector_bits

```mach
pub fun vector_bits(mt: *Match, v: opt[mirl.ir.id.Value]) u64
```

the bits the `lanes` of a vector value hold between them

### lane_index

```mach
pub fun lane_index(mt: *Match) opt[u32]
```

the lane the root's lane immediate names, none where it states none

### reach_of

```mach
pub fun reach_of(mt: *Match, at: mirl.ir.id.Symbol) opt[Reach]
```

how the target's address model reaches a symbol, none for a target with no model

### reached

```mach
pub fun reached(mt: *Match) opt[Reach]
```

how the target's address model reaches the address a rule builds (`built`), the constant of a materialisation or the
function's address of a func.addr, none for a value that is no address or a target with no model. an address past
its symbol is the selection's to finish where the relocation carries no offset, as a slot of the global offset table
does

### thread_access

```mach
pub fun thread_access(mt: *Match) opt[Access]
```

how a thread-local variable a rule builds the address of is reached (`reached`), none for any other value

### clean

```mach
pub fun clean(mt: *Match, v: mirl.ir.id.Value) bool
```

whether a value is a condition every register target keeps 0 or 1 in its
whole register: a scalar comparison's result, which each table's comparison
rules make so, the flag of an overflow-checked operation, which each table's
rule writes the same way, a load of an i1, a byte the ir holds to 0 or 1 that every
table loads extended through the whole register, the zero extension of such
a value, or the parameter of a block with one edge into it whose argument is
one. a chain of more such parameters than the body has blocks is a cycle no
entry reaches, and is not followed. each extension widens, so a chain of
them ends

### clean_operand

```mach
pub fun clean_operand(mt: *Match) bool
```

a guard hook: operand 0 of node 0 is a clean condition, so its zero
extension is the value as it stands

### shape

```mach
pub fun shape(mt: *Match, v: mirl.ir.id.Value) res[mirl.ir.type.table.Shape, mirl.ir.type.table.Error]
```

the shape of the type of a value

### reads

```mach
pub fun reads(m: *mirl.ir.module.Module, b: *mirl.ir.function.Body, d: *InstructionData, bits: u32) bool
```

whether operand 0 of an instruction is an integer of `bits` bits, as a node that states what it reads asks

### formed

```mach
pub fun formed(mt: *Match, f: *AddressForm, covers: *Slice[bool]) bool
```

whether the address of access `mt.nodes[0]`, read at its operand 0, takes address form `f`, the instruction each node
of the form after its first matched filled into `mt`, for an emitter that has no rules and asks a form of each access
itself, as wasm's of each load and store. a node matches the instruction whose result its parent reads at its
operand, of its opcode, with its constants, where `covers` holds the result, so the emitter folds what it covers into
the access. a form with a user node, written back, or an exchanged one is the selection engine's alone and takes no
access here

| Parameter | |
| :--- | :--- |
| `mt` | the match, its node 0 the access |
| `f` | the form |
| `covers` | per value, whether a node may cover the instruction defining it |

