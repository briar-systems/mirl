[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **plan**

# mirl.opt.pack.plan

the groups that store while they are judged, none made yet (doc/analysis/pack.md)

a group's loads are judged by what the stores ahead of them will write, which another group's judging changes. the
plan holds what each store will write, the groups and who read each store, so a store that comes to write something
else has the groups that read it judged again and no others

Source: [`src/opt/pack/plan.mach`](../../../../src/opt/pack/plan.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Share`](#share) | `rec` | what a store writes as a lane of a group |
| [`Group`](#group) | `rec` | a group noted |
| [`Plan`](#plan) | `rec` | the plan of one function |

| Functions | |
| :--- | :--- |
| [`make`](#make) | an empty plan, which holds nothing until `size` |
| [`dnit`](#dnit) | give back a plan's storage |
| [`size`](#size) | make room in an empty plan for a function's instructions, no store of them taken |
| [`note`](#note) | note a group, a reader of each store it `met` |
| [`noted`](#noted) | whether the stores at `count` roots will write side by side as one group's |
| [`settle`](#settle) | have a store write what it was judged to since it was last settled, none where no group noted since takes it, and where that is another share, its readers judged again |
| [`next`](#next) | take up the next group to be judged again, which the plan holds no more |

---

## Types

### Share

```mach
pub rec Share {
    lane:  u32;
    count: u32;
}
```

what a store writes as a lane of a group

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `u32` | its lane |
| `count` | `u32` | the group's lanes, zero for a store no group takes |

### Group

```mach
pub rec Group {
    at:      Block;
    from:    usize;
    count:   usize;
    waiting: bool;
}
```

a group noted

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Block` | its block |
| `from` | `usize` | where its stores start in the plan's `members`, lane order |
| `count` | `usize` | how many, zero once the group was taken up to be judged again, which notes what stays of it anew |
| `waiting` | `bool` | it is among those to be judged again |

### Plan

```mach
pub rec Plan {
    shares:  std.collections.vector.Vector[Share];
    judged:  std.collections.vector.Vector[Share];
    whole:   std.collections.vector.Vector[u32];
    groups:  std.collections.vector.Vector[Group];
    members: std.collections.vector.Vector[Instruction];
    met:     std.collections.vector.Vector[Instruction];
    first:   std.collections.vector.Vector[u32];
    readers: std.collections.vector.Vector[Reader];
    queue:   std.collections.vector.Vector[u32];
    head:    usize;
}
```

the plan of one function

| Field | Type | |
| :--- | :--- | :--- |
| `shares` | `std.collections.vector.Vector[Share]` | by instruction, what each store will write |
| `judged` | `std.collections.vector.Vector[Share]` | by instruction, what each store will write by the groups noted since it was last settled |
| `whole` | `std.collections.vector.Vector[u32]` | by instruction, the lanes of the vector load judged to wait for no store whose first lane's load it is, zero for none |
| `groups` | `std.collections.vector.Vector[Group]` | the groups noted |
| `members` | `std.collections.vector.Vector[Instruction]` | their stores |
| `met` | `std.collections.vector.Vector[Instruction]` | the stores the group being judged read |
| `first` | `std.collections.vector.Vector[u32]` | by instruction, a store's first reader, NONE for none |
| `readers` | `std.collections.vector.Vector[Reader]` | the readers, each a link of its store's list |
| `queue` | `std.collections.vector.Vector[u32]` | the groups to be judged again, those behind `head` done |
| `head` | `usize` | the next of them |

## Functions

### make

```mach
pub fun make(a: *std.allocator.Allocator) Plan
```

an empty plan, which holds nothing until `size`

### dnit

```mach
pub fun dnit(p: *Plan)
```

give back a plan's storage

### size

```mach
pub fun size(p: *Plan, count: usize) err[std.allocator.Error]
```

make room in an empty plan for a function's instructions, no store of them taken

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| `count` | how many instructions there are |
| **returns** | ok, or the allocator's refusal |

### note

```mach
pub fun note(p: *Plan, at: Block, roots: *Instruction, count: usize) err[std.allocator.Error]
```

note a group, a reader of each store it `met`

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| `at` | the group's block |
| `roots` | its stores, lane order |
| `count` | how many |
| **returns** | ok, or the allocator's refusal |

### noted

```mach
pub fun noted(p: *Plan, roots: *Instruction, count: usize) bool
```

whether the stores at `count` roots will write side by side as one group's

### settle

```mach
pub fun settle(p: *Plan, store: Instruction) err[std.allocator.Error]
```

have a store write what it was judged to since it was last settled, none where no group noted since takes it, and
where that is another share, its readers judged again

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| `store` | the store |
| **returns** | ok, or the allocator's refusal |

### next

```mach
pub fun next(p: *Plan) opt[Group]
```

take up the next group to be judged again, which the plan holds no more

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| **returns** | the group as it stood, none where none is left |

