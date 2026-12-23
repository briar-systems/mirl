[mirl](../README.md) / [machine](README.md) / **configure**

# mirl.machine.configure

the insertion of the instructions that establish a configuration state

an instruction whose register groups turn on a configuration state states
the one it runs under, as a vector add states the element width and
grouping that form its groups. this runs after allocation and the frame, where
every operand is a location, and inserts the set's establishing
instructions before each instruction whose state differs from the one in
force, of the first of the set's forms that fits that state. the
state in force is unknown at the entry and after a call, and an
instruction masc's hooks say sets a state leaves that one in force, while
one whose state its operands decide leaves it unknown. a block starts in
the state every block that jumps to it ends in, unknown where two differ or
one ends in none (`entered`), so a loop whose state its body never changes
keeps it across its back edge. a block whose first instruction to need a
state needs one that some block jumping to it ends in, and the others do
not, has it established at the end of each other one that jumps only to it,
ahead of its jumps, so a loop's state is set once before the loop rather
than on every trip (`led`). a part of the
establishing instruction the set leaves to a scratch register takes an
allowed register the convention clobbers or the frame saves that holds no
value there. where none is free, an allowed register of the stack
pointer's class the part admits is saved to one of the frame's emergency
slots before the establishing instructions and restored after them. every
other instruction is copied, and the call frame facts and origins follow
the instructions they name.

nothing here names a set: the forms, their rows and their parts are the
set's StateRules, read as data, and the states are masc's.

Source: [`src/machine/configure.mach`](../../../src/machine/configure.mach)

Uses types from [`mirl.machine.alloc.live`](alloc/live.md), [`mirl.machine.alloc.location`](alloc/location.md), [`mirl.machine.frame.code`](frame/code.md), [`mirl.machine.function`](function.md), [`mirl.machine.vstate`](vstate.md).

| Type | | |
| :--- | :--- | :--- |
| [`Field`](#field) | `def` | an immediate of an establishing instruction, computed from the state it establishes, as rvv's vector type or vector length |
| [`Part`](#part) | `tag` | what an operand of an establishing instruction holds |
| [`Parts`](#parts) | `rec` | the parts of an establishing instruction, one per operand of its row |
| [`Step`](#step) | `rec` | one instruction of a form |
| [`Steps`](#steps) | `rec` | the instructions of a form, in order |
| [`Form`](#form) | `rec` | one way a set establishes a state |
| [`StateRules`](#staterules) | `rec` | how a set establishes its configuration state: the first of its forms that fits the state |
| [`Request`](#request) | `rec` | what the insertion reads beside the framed function |
| [`Error`](#error) | `tag` | why a function's states were not established |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`scratches`](#scratches) | the scratch registers the establishing form of a set's rules that takes the most takes |
| [`configure`](#configure) | insert the instructions establishing the configuration states the instructions of a framed function run under |

---

## Types

### Field

```mach
pub def Field: fun(mirl.machine.vstate.State) i64
```

an immediate of an establishing instruction, computed from the state it
establishes, as rvv's vector type or vector length

### Part

```mach
pub tag Part: u8 {
    scratch: u8;
    fixed:   masc.core.register.Id;
    field:   Field;
}
```

what an operand of an establishing instruction holds

| Case | Payload | |
| :--- | :--- | :--- |
| `scratch` | `u8` | the free register of this index, which one instruction of the form writes and a later one may read, and nothing after the form |
| `fixed` | `masc.core.register.Id` | this register |
| `field` | `Field` | an immediate computed from the state established |

### Parts

```mach
pub rec Parts {
    at:  *Part;
    len: u32;
}
```

the parts of an establishing instruction, one per operand of its row

### Step

```mach
pub rec Step {
    row:   *masc.core.row.Row;
    parts: Parts;
}
```

one instruction of a form

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `*masc.core.row.Row` | its row |
| `parts` | `Parts` | what each of its operands holds |

### Steps

```mach
pub rec Steps {
    at:  *Step;
    len: u32;
}
```

the instructions of a form, in order

### Form

```mach
pub rec Form {
    fits:  fun(mirl.machine.vstate.State) bool;
    steps: Steps;
}
```

one way a set establishes a state

| Field | Type | |
| :--- | :--- | :--- |
| `fits` | `fun(mirl.machine.vstate.State) bool` | whether the form establishes the state, as an immediate it needs fits its operand |
| `steps` | `Steps` | its instructions |

### StateRules

```mach
pub rec StateRules {
    at:  *Form;
    len: u32;
}
```

how a set establishes its configuration state: the first of its forms that
fits the state

### Request

```mach
pub rec Request {
    at:        *Locations;
    context:   *masc.core.state.Context;
    clobbered: Slice[masc.core.register.Id];
    allowed:   Slice[Physical];
    rules:     *StateRules;
    code:      *Admitted;
}
```

what the insertion reads beside the framed function

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Locations` | the locations of the target |
| `context` | `*masc.core.state.Context` | the selection's context |
| `clobbered` | `Slice[masc.core.register.Id]` | the registers a call clobbers, which a function writes freely |
| `allowed` | `Slice[Physical]` | the locations the allocator was allowed to assign |
| `rules` | `*StateRules` | how the set establishes its state, nil for a set with none |
| `code` | `*Admitted` | the target's frame code bound to the selection, which saves and restores a register scavenged for a scratch |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    live:      mirl.machine.alloc.live.Error;
    unlocated: mirl.machine.alloc.location.Unlocated;
    made:      mirl.machine.function.Error;
    code:      mirl.machine.frame.code.Error;
    scratch:   Instruction;
    shape:     Instruction;
    hooks:     Instruction;
}
```

why a function's states were not established

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `live` | `mirl.machine.alloc.live.Error` | the liveness of the framed function was refused |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register the locations do not hold |
| `made` | `mirl.machine.function.Error` | the function's maker refused an instruction or a block |
| `code` | `mirl.machine.frame.code.Error` | the frame code refused the save or restore of a scavenged register |
| `scratch` | `Instruction` | an instruction before which no candidate register is free and none is left to scavenge through the frame's emergency slots |
| `shape` | `Instruction` | an instruction whose rules state a part their row's operand does not admit, or parts of another count than its operands |
| `hooks` | `Instruction` | an instruction that states a state of a set with no configuration hooks |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### scratches

```mach
pub fun scratches(rules: *StateRules) u32
```

the scratch registers the establishing form of a set's rules that takes
the most takes

| Parameter | |
| :--- | :--- |
| `rules` | the rules, nil for a set with none |
| **returns** | how many scratches its form that names the most names |

### configure

```mach
pub fun configure(a: *std.allocator.Allocator, x: *Framed, r: *Request) err[Error]
```

insert the instructions establishing the configuration states the
instructions of a framed function run under

| Parameter | |
| :--- | :--- |
| `a` | the allocator the written function takes |
| `x` | the framed function, every operand a location or a slot, replaced by the one written when every state is established and unchanged when one is refused or none is stated |
| `r` | what the insertion reads beside it |
| **returns** | ok, or why a state was not established |

