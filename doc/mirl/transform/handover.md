[mirl](../README.md) / [transform](README.md) / **handover**

# mirl.transform.handover

transfer of aggregate ownership through a slot

Source: [`src/transform/handover.mach`](../../../src/transform/handover.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`touches`](#touches) | whether an instruction reads or writes memory, as its opcode row states, an opcode with no row taken to do both |
| [`untouched_between`](#untouched_between) | whether `last` follows `first` in its block with nothing between them reading or writing memory |
| [`stands_before`](#stands_before) | whether a value stands before an instruction it is used at in that instruction's block: a parameter or constant, a result of another block, which dominates every use there, or one earlier in the block |
| [`stands_until`](#stands_until) | whether the memory load `l` read still holds what it read at a later instruction `at` of its block: nothing between the two writes memory but into a call's outgoing argument area, which no load reads, or into another slot whose address goes nowhere but its own accesses and markers (`writes_apart`) |
| [`stands_across`](#stands_across) | whether the memory load `l` read still holds what it read at an instruction `at` the load dominates, in any block |
| [`dies_past`](#dies_past) | whether nothing reads the memory of the slot whose alloca is `root` past instruction `at` while it holds what it held there: on every path on from `at`, the loop back to it too, a marker of the slot's storage or a return comes before any instruction that may read the slot (`meeting`) |
| [`loaded`](#loaded) | the load a value is the result of, placed and neither volatile nor kept, none for another value |
| [`home`](#home) | the stack slot every return of a body hands back whole as its operand `at`: each return's operand is a load of the slot's address in the return's block, with nothing touching memory between the two, of the type the slot holds |
| [`stored`](#stored) | the store a call's result `at` is stored whole by: its one use, unbound, a store of it whole, neither volatile nor kept, with nothing touching memory between the call and the store, at an address that stands before the call |
| [`destination`](#destination) | the store a call's result `at` is handed to: the store it is stored whole by (`stored`), stating an alignment of at least `align`, into memory the callee cannot name by any other route (`unreached`) |
| [`stored_whole`](#stored_whole) | the stack slot use `u` of value `v` stores it whole into: a store of `v` alone, neither volatile nor kept, at the address of a slot that is not kept and holds `v`'s type |
| [`lent`](#lent) | the stack slot a parameter is lent in: the slot use `u` stores parameter `v` whole into (`stored_whole`), which nothing else writes (`overlap.read_only`), aligned no higher than `align`, the alignment of the memory read in its place, and bound to no variable, since the debug information states no location in that memory |
| [`own_before`](#own_before) | whether every instruction ahead of `u` in its block writes no memory but the body's own stack slots (`own_write`), so memory of a caller holds at `u` the bytes it held where the block was entered |
| [`unwritten`](#unwritten) | whether the memory at `source` of caller body `fb` holds the same bytes for as long as a copy of callee body `gb` runs: it is memory the callee cannot name by any route (`unreached`), or the callee writes no memory but its own stack slots (`own_write`) |

---

## Functions

### touches

```mach
pub fun touches(b: *Body, i: Instruction) bool
```

whether an instruction reads or writes memory, as its opcode row states, an opcode with no row taken to do both

### untouched_between

```mach
pub fun untouched_between(b: *Body, first: Instruction, last: Instruction) bool
```

whether `last` follows `first` in its block with nothing between them reading or writing memory

### stands_before

```mach
pub fun stands_before(b: *Body, v: Value, at: Instruction) bool
```

whether a value stands before an instruction it is used at in that instruction's block: a parameter or constant, a
result of another block, which dominates every use there, or one earlier in the block

### stands_until

```mach
pub fun stands_until(b: *Body, l: Instruction, at: Instruction) bool
```

whether the memory load `l` read still holds what it read at a later instruction `at` of its block: nothing between
the two writes memory but into a call's outgoing argument area, which no load reads, or into another slot whose
address goes nowhere but its own accesses and markers (`writes_apart`). the abi legalisation reads an argument at
its call by it, and the inliner an argument's memory in its copy

### stands_across

```mach
pub fun stands_across(a: *std.allocator.Allocator, b: *Body, g: *Graph, l: Instruction, at: Instruction) res[bool, std.allocator.Error]
```

whether the memory load `l` read still holds what it read at an instruction `at` the load dominates, in any block.
in the load's block it does by `stands_until`. in another, the load's address must be formed from a stack slot whose
address goes nowhere but its own accesses and markers, so only an access through that slot can write it
(`overlap.writers`), and no such write, a marker of its storage among them, may lie where a path leaves the load and
later reaches `at`: past the load in its block or in a block a path from the load's block enters, and ahead of `at`
in its block or in a block from which a path enters the block of `at`. a load the path runs again only reads what
stands then, so the test asks more than it needs and never less

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk takes |
| `b` | the body |
| `g` | the graph of its blocks |
| `l` | the load |
| `at` | the instruction its memory is read at |
| **returns** | whether that memory stands there |

### dies_past

```mach
pub fun dies_past(a: *std.allocator.Allocator, b: *Body, g: *Graph, root: Value, at: Instruction) res[bool, std.allocator.Error]
```

whether nothing reads the memory of the slot whose alloca is `root` past instruction `at` while it holds what it held
there: on every path on from `at`, the loop back to it too, a marker of the slot's storage or a return comes before
any instruction that may read the slot (`meeting`). the abi legalisation hands a call such a slot in place of a copy
by reference of it, since nothing sees what the callee writes there

### loaded

```mach
pub fun loaded(b: *Body, v: Value) opt[Instruction]
```

the load a value is the result of, placed and neither volatile nor kept, none for another value

### home

```mach
pub fun home(b: *Body, rets: Slice[Instruction], at: usize) opt[Instruction]
```

the stack slot every return of a body hands back whole as its operand `at`: each return's operand is a load of the
slot's address in the return's block, with nothing touching memory between the two, of the type the slot holds. the
slot is not kept and its address goes nowhere but its own accesses and storage markers. none where there is no
return or no such slot

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `rets` | its returns |
| `at` | which operand of each |
| **returns** | the slot's alloca |

### stored

```mach
pub fun stored(b: *Body, c: Instruction, at: usize) opt[Instruction]
```

the store a call's result `at` is stored whole by: its one use, unbound, a store of it whole, neither volatile nor
kept, with nothing touching memory between the call and the store, at an address that stands before the call. none
for any other use

| Parameter | |
| :--- | :--- |
| `b` | the caller's body |
| `c` | the call |
| `at` | which of its results |
| **returns** | the store |

### destination

```mach
pub fun destination(b: *Body, c: Instruction, at: usize, align: u64, carrier: opt[Value]) opt[Instruction]
```

the store a call's result `at` is handed to: the store it is stored whole by (`stored`), stating an alignment of at
least `align`, into memory the callee cannot name by any other route (`unreached`). none keeps the result a value of
its own

| Parameter | |
| :--- | :--- |
| `b` | the caller's body |
| `c` | the call |
| `at` | which of its results |
| `align` | the alignment the callee builds the result at |
| `carrier` | the caller's own carrier, none for none |
| **returns** | the store |

### stored_whole

```mach
pub fun stored_whole(b: *Body, u: Instruction, v: Value) opt[Instruction]
```

the stack slot use `u` of value `v` stores it whole into: a store of `v` alone, neither volatile nor kept, at the
address of a slot that is not kept and holds `v`'s type. none for any other use

### lent

```mach
pub fun lent(m: *Module, b: *Body, u: Instruction, v: Value, align: u64) res[opt[Instruction], mirl.pass.refusal.Error]
```

the stack slot a parameter is lent in: the slot use `u` stores parameter `v` whole into (`stored_whole`), which
nothing else writes (`overlap.read_only`), aligned no higher than `align`, the alignment of the memory read in its
place, and bound to no variable, since the debug information states no location in that memory. none keeps the
slot and the store

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body |
| `u` | the use of the parameter |
| `v` | the parameter |
| `align` | the alignment of the memory the parameter would be read in |
| **returns** | the slot's alloca |

### own_before

```mach
pub fun own_before(m: *Module, b: *Body, u: Instruction) bool
```

whether every instruction ahead of `u` in its block writes no memory but the body's own stack slots (`own_write`),
so memory of a caller holds at `u` the bytes it held where the block was entered

### unwritten

```mach
pub fun unwritten(m: *Module, fb: *Body, source: Value, gb: *Body) bool
```

whether the memory at `source` of caller body `fb` holds the same bytes for as long as a copy of callee body `gb`
runs: it is memory the callee cannot name by any route (`unreached`), or the callee writes no memory but its own
stack slots (`own_write`). the caller runs none of its own instructions while the copy runs

