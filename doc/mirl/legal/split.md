[mirl](../README.md) / [legal](README.md) / **split**

# mirl.legal.split

the walk of a function that splits its values

a legalisation that takes a value of a type apart into values of others, a wide integer into words, a vector into the
runs a unit holds, an aggregate into its leaves, meets the same four problems whatever the parts are. an instruction
can be rewritten only once what it reads is split, whatever block defines it. a block parameter becomes one parameter
per part before any argument is split, since a loop passes itself what it computes. every edge then passes the parts
in the order the parameters were added. what was split goes at the end, all of it at once, as the parts of a loop read
one another until then. a splitting holds that state, and the pass states what its own parts are (`Parts`) and
rewrites the instructions.

the walk makes parameters, arguments and the zeros an edge passes until its arguments are split, and never adds a
block or changes where an edge goes. a parameter added is secret where the pass says its part is, so nothing here
makes a secret public.

Source: [`src/legal/split.mach`](../../../src/legal/split.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Parameter`](#parameter) | `rec` | a block parameter split |
| [`Splitting`](#splitting) | `rec` | a function whose values are being split |
| [`Parts`](#parts) | `rec` | what a pass states of its parts |
| [`Piece`](#piece) | `rec` | the parameter one part of a split parameter is passed in |

| Functions | |
| :--- | :--- |
| [`open`](#open) | a splitting of function `f`, of body `b`, with no instruction to split yet |
| [`list`](#list) | state that an instruction the function had when the walk began is one to split |
| [`leave`](#leave) | state that an instruction was split and nothing takes its place, so `remove` takes it out |
| [`parameters`](#parameters) | whether a block other than the entry has a parameter to split |
| [`order`](#order) | order the listed instructions so each follows those defining what it reads, whatever block holds it |
| [`split_parameters`](#split_parameters) | split every parameter to split of a block other than the entry, each edge passing zeros until `split_edges` |
| [`split_edges`](#split_edges) | pass every edge into a block whose parameters were split the parts of its arguments |
| [`salvage`](#salvage) | keep what the records that read a value taken out can still say, before `remove` |
| [`remove`](#remove) | take out the instructions left and the parameters split, which only each other and the edges into the split blocks still read |

---

## Types

### Parameter

```mach
pub rec Parameter {
    block: Block;
    index: u32;
    old:   Value;
}
```

a block parameter split

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | its block |
| `index` | `u32` | its position among the parameters the block had |
| `old` | `Value` | the parameter |

### Splitting

```mach
pub rec Splitting {
    m:      *Module;
    f:      Function;
    b:      *Body;
    keep:   *std.allocator.Allocator;
    states: std.collections.vector.Vector[u8];
    order:  std.collections.vector.Vector[Instruction];
    gone:   std.collections.vector.Vector[Instruction];
    params: std.collections.vector.Vector[Parameter];
    before: std.collections.vector.Vector[u32];
}
```

a function whose values are being split

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `f` | `Function` | the function |
| `b` | `*Body` | its body |
| `keep` | `*std.allocator.Allocator` | storage that lives until the visit ends |
| `states` | `std.collections.vector.Vector[u8]` | one per instruction the function had when the walk began, where the walk of definitions is with it |
| `order` | `std.collections.vector.Vector[Instruction]` | the instructions to split, each after those defining what it reads (`order`) |
| `gone` | `std.collections.vector.Vector[Instruction]` | the instructions split whose place nothing takes, taken out by `remove` |
| `params` | `std.collections.vector.Vector[Parameter]` | the parameters split, by block and then position |
| `before` | `std.collections.vector.Vector[u32]` | for each block, how many parameters it had before its own were split, UNTOUCHED for a block none of whose were |

### Parts

```mach
pub rec Parts[W] {
    splits: fun(*W, Type) bool;
    types:  fun(*W, Type, *std.collections.vector.Vector[Piece]) err[mirl.pass.refusal.Error];
    hold:   fun(*W, Parameter, Slice[Value]) err[mirl.pass.refusal.Error];
    begin:  fun(*W, Instruction);
    fetch:  fun(*W, Value, Type, *std.collections.vector.Vector[Value]) err[mirl.pass.refusal.Error];
    end:    fun(*W) err[mirl.pass.refusal.Error];
}
```

what a pass states of its parts

| Field | Type | |
| :--- | :--- | :--- |
| `[W]` |  | the pass's own state |
| `splits` | `fun(*W, Type) bool` | whether a block parameter of a type is split |
| `types` | `fun(*W, Type, *std.collections.vector.Vector[Piece]) err[mirl.pass.refusal.Error]` | the type of each part of a parameter of a type, in order, and whether the part is as secret as the parameter |
| `hold` | `fun(*W, Parameter, Slice[Value]) err[mirl.pass.refusal.Error]` | keep the parameters added for one split, one per part |
| `begin` | `fun(*W, Instruction)` | start making the parts an edge of a terminator passes |
| `fetch` | `fun(*W, Value, Type, *std.collections.vector.Vector[Value]) err[mirl.pass.refusal.Error]` | the parts of an argument for a parameter of a type, in the order of `types` |
| `end` | `fun(*W) err[mirl.pass.refusal.Error]` | the end of what `begin` started: ok, or the first failure |

### Piece

```mach
pub rec Piece {
    type:   Type;
    public: bool;
}
```

the parameter one part of a split parameter is passed in

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `Type` | its type |
| `public` | `bool` | it is public though the parameter is secret, as the address of a slot is |

## Functions

### open

```mach
pub fun open(m: *Module, f: Function, b: *Body, keep: *std.allocator.Allocator) res[Splitting, mirl.pass.refusal.Error]
```

a splitting of function `f`, of body `b`, with no instruction to split yet

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `f` | the function |
| `b` | its body |
| `keep` | storage that lives until the visit ends |
| **returns** | the splitting, or why there was no storage |

### list

```mach
pub fun list(s: *Splitting, i: Instruction)
```

state that an instruction the function had when the walk began is one to split

### leave

```mach
pub fun leave(s: *Splitting, i: Instruction) err[mirl.pass.refusal.Error]
```

state that an instruction was split and nothing takes its place, so `remove` takes it out

### parameters

```mach
pub fun parameters[W](s: *Splitting, w: *W, parts: *Parts[W]) bool
```

whether a block other than the entry has a parameter to split

### order

```mach
pub fun order[W](s: *Splitting, w: *W, past: fun(*W, Instruction) opt[Value], cycle: str) err[mirl.pass.refusal.Error]
```

order the listed instructions so each follows those defining what it reads, whatever block holds it

| Parameter | |
| :--- | :--- |
| `[W]` | the pass's own state |
| `s` | the splitting, whose `order` is made |
| `w` | the pass's own |
| `past` | a value an instruction's rewrite reads past its operands, which it follows too, none for one that reads none |
| `cycle` | the refusal of listed instructions that define one another, which only code no path reaches does |
| **returns** | ok, or why there is no order |

### split_parameters

```mach
pub fun split_parameters[W](s: *Splitting, w: *W, parts: *Parts[W]) err[mirl.pass.refusal.Error]
```

split every parameter to split of a block other than the entry, each edge passing zeros until `split_edges`

| Parameter | |
| :--- | :--- |
| `[W]` | the pass's own state |
| `s` | the splitting |
| `w` | the pass's own |
| `parts` | its parts |
| **returns** | ok, or why a parameter could not be split |

### split_edges

```mach
pub fun split_edges[W](s: *Splitting, w: *W, parts: *Parts[W]) err[mirl.pass.refusal.Error]
```

pass every edge into a block whose parameters were split the parts of its arguments

| Parameter | |
| :--- | :--- |
| `[W]` | the pass's own state |
| `s` | the splitting, whose parameters are split |
| `w` | the pass's own |
| `parts` | its parts |
| **returns** | ok, or why an argument's parts could not be passed |

### salvage

```mach
pub fun salvage[W](s: *Splitting, w: *W, keep: fun(*W, Value) err[mirl.pass.refusal.Error]) err[mirl.pass.refusal.Error]
```

keep what the records that read a value taken out can still say, before `remove`

| Parameter | |
| :--- | :--- |
| `[W]` | the pass's own state |
| `s` | the splitting |
| `w` | the pass's own |
| `keep` | what the pass does for the records of one value: the first result of an instruction left, or a parameter split |
| **returns** | ok, or the first refusal |

### remove

```mach
pub fun remove(s: *Splitting) err[mirl.pass.refusal.Error]
```

take out the instructions left and the parameters split, which only each other and the edges into the split blocks
still read

