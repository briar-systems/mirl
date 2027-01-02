[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **model**

# mirl.opt.vectorise.nest.model

the records of the nest form (`mirl.opt.vectorise.nest`)

an outer trip is its part ahead of the inner loop, the inner loop, and its part after it. how each value differs from
one outer trip to the next (`Way`) is read once, and everything else follows from it.

Source: [`src/opt/vectorise/nest/model.mach`](../../../../../src/opt/vectorise/nest/model.mach)

Uses types from [`mirl.target.remark`](../../../target/remark.md).

| Type | | |
| :--- | :--- | :--- |
| [`Way`](#way) | `tag` | how a value of a nest differs from one outer trip to the next |
| [`Part`](#part) | `rec` | the instructions of one part of an outer trip, its branches aside |
| [`Clash`](#clash) | `rec` | a store after the inner loop and another access of the nest that a test ahead of the nest holds apart |
| [`Turn`](#turn) | `rec` | what each lane of a nest runs in its turn, the lanes one after the other, once the inner loop has run for all of them: the outer trip as it is, with what the inner loop left in that loop's place |
| [`Departure`](#departure) | `rec` | a way out of the inner loop |
| [`Frozen`](#frozen) | `rec` | a value of the inner loop that what runs after it reads where a lane left on a trip of its own, so it is kept as it was on that trip |
| [`Parting`](#parting) | `rec` | how the lanes of a nest part, where one may leave the inner loop on another trip than the next (`nest.mask`) |
| [`Nest`](#nest) | `rec` | a nest the form may take |
| [`Reading`](#reading) | `tag` | what reading a loop as a nest found |
| [`Work`](#work) | `rec` | the instructions of a part of a nest, over `COPIED` trips of it, as the unroller copies either form of the inner loop |
| [`Level`](#level) | `rec` | a nest planned at one count of lanes |
| [`Lanes`](#lanes) | `rec` | the values of one level as it is emitted |

---

## Types

### Way

```mach
pub tag Way: u8 {
    same;
    steps: i64;
    lanes;
    carried;
}
```

how a value of a nest differs from one outer trip to the next

| Case | Payload | |
| :--- | :--- | :--- |
| `same` |  | it is one value on every outer trip |
| `steps` | `i64` | it is that much more on each outer trip than on the one before, an integer wrapped to its type or an address in bytes |
| `lanes` |  | each outer trip has one of its own, computed from nothing a trip before it left |
| `carried` |  | it reads what an outer trip before it left, so it is known only once that trip has run |

### Part

```mach
pub rec Part {
    order:  std.collections.vector.Vector[Instruction];
    loads:  std.collections.vector.Vector[Instruction];
    stores: std.collections.vector.Vector[Instruction];
    acc:    Accesses;
    apart:  Instruction;
}
```

the instructions of one part of an outer trip, its branches aside

| Field | Type | |
| :--- | :--- | :--- |
| `order` | `std.collections.vector.Vector[Instruction]` | each, as the part runs them |
| `loads` | `std.collections.vector.Vector[Instruction]` | each load of them whose address moves by what it loads on each outer trip |
| `stores` | `std.collections.vector.Vector[Instruction]` | each store of them |
| `acc` | `Accesses` | the operations of them that differ by lane, which a plan computes as vectors. it holds nothing else |
| `apart` | `Instruction` | the first load or store of them no vector and no one scalar stands for, NO_INSTRUCTION for none: its address moves by other than what it loads or stores, or it is a store whose address does not move |

### Clash

```mach
pub rec Clash {
    write: Instruction;
    other: Instruction;
    wrote: Reach;
    met:   Reach;
}
```

a store after the inner loop and another access of the nest that a test ahead of the nest holds apart

| Field | Type | |
| :--- | :--- | :--- |
| `write` | `Instruction` | the store |
| `other` | `Instruction` | the other access |
| `wrote` | `Reach` | the bytes the store may reach over the whole nest |
| `met` | `Reach` | those the other may |

### Turn

```mach
pub rec Turn {
    blocks: std.collections.vector.Vector[Block];
    given:  std.collections.vector.Vector[Value];
}
```

what each lane of a nest runs in its turn, the lanes one after the other, once the inner loop has run for all of them: the
outer trip as it is, with what the inner loop left in that loop's place. so the prefix is run again for what the
blocks read of it, and whatever it does that the inner loop needs nothing of is done there alone

| Field | Type | |
| :--- | :--- | :--- |
| `blocks` | `std.collections.vector.Vector[Block]` | the blocks after the inner loop, which the lane runs as they are |
| `given` | `std.collections.vector.Vector[Value]` | the parameters of the inner loop the blocks read |

### Departure

```mach
pub rec Departure {
    exit:  Exit;
    edge:  usize;
    own:   bool;
    place: u32;
}
```

a way out of the inner loop

| Field | Type | |
| :--- | :--- | :--- |
| `exit` | `Exit` | the branch, the value it tests and where it leaves |
| `edge` | `usize` | the edge of the branch that leaves |
| `own` | `bool` | each lane tests a value of its own, so some may leave where others go on. the others leave all at once |
| `place` | `u32` | the number of where it leads and what it passes there, alike for two that lead to one block with the same values |

### Frozen

```mach
pub rec Frozen {
    value: Value;
    head:  opt[usize];
    lanes: bool;
}
```

a value of the inner loop that what runs after it reads where a lane left on a trip of its own, so it is kept as it was
on that trip

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `Value` | the value |
| `head` | `opt[usize]` | for a parameter of the inner header, its position |
| `lanes` | `bool` | a vector stands for it in the loop already |

### Parting

```mach
pub rec Parting {
    ways:   std.collections.vector.Vector[Departure];
    own:    usize;
    places: u32;
    mask:   Type;
    frozen: std.collections.vector.Vector[Frozen];
    passed: opt[Value];
}
```

how the lanes of a nest part, where one may leave the inner loop on another trip than the next (`nest.mask`)

the lanes go round together for as long as two of them are in the loop, and a mask holds which are. then each takes its
turn: one that had left goes on from where it left with what was frozen, and one still in the loop goes round the rest
of its trips alone first, in a copy of the loop as it was. so a way out all lanes take at once needs nothing of its
own, as they all take it in that copy

| Field | Type | |
| :--- | :--- | :--- |
| `ways` | `std.collections.vector.Vector[Departure]` | the ways out of the inner loop in the order a trip tests them, the header's first |
| `own` | `usize` | how many of them each lane takes for itself. with none the lanes never part, and no mask is kept |
| `places` | `u32` | how many places those lead to. where there is more than one each lane keeps the number of its own |
| `mask` | `Type` | the type of the mask's lanes, integers as wide as the first own way out compares |
| `frozen` | `std.collections.vector.Vector[Frozen]` | what is kept of the trip a lane left on |
| `passed` | `opt[Value]` | the header's test where no lane takes that way out for itself and what runs after the loop reads it: a lane that left had passed it on that trip, so it is what it is on a trip that goes on and nothing is kept of it |

### Nest

```mach
pub rec Nest {
    n:       u32;
    m:       u32;
    outer:   Shape;
    inner:   Shape;
    parting: opt[Parting];
    leaving: usize;
    prefix:  Block;
    suffix:  Block;
    turn:    opt[Turn];
    next:    std.collections.vector.Vector[Way];
    ways:    std.collections.map.Map[Value, Way];
    before:  Part;
    lent:    std.collections.vector.Vector[Value];
    apiece:  bool;
    within:  Part;
    after:   Part;
    clashes: std.collections.vector.Vector[Clash];
    aligned: std.collections.map.Map[Instruction, u64];
}
```

a nest the form may take

| Field | Type | |
| :--- | :--- | :--- |
| `n` | `u32` | the outer loop |
| `m` | `u32` | the inner one |
| `outer` | `Shape` | the outer loop's shape, its trip left empty |
| `inner` | `Shape` | the inner loop's, whose start and bound are one for every outer trip where the lanes do not part |
| `parting` | `opt[Parting]` | how the lanes part, none where all run one count of trips of the inner loop |
| `leaving` | `usize` | the edge of the inner header's branch that leaves the inner loop |
| `prefix` | `Block` | the block ahead of the inner loop, which runs on into the inner header |
| `suffix` | `Block` | the block the inner loop leaves to. it is the outer loop's latch where the lanes run it together |
| `turn` | `opt[Turn]` | what each lane runs in its turn, none where the lanes run the suffix together |
| `next` | `std.collections.vector.Vector[Way]` | for each parameter of the outer header, how it moves |
| `ways` | `std.collections.map.Map[Value, Way]` | how each value of the nest differs by outer trip |
| `before` | `Part` | what the prefix runs ahead of the inner loop: all of it, or where the lanes take turns what that loop needs |
| `lent` | `std.collections.vector.Vector[Value]` | what the inner loop reads as vectors that is made ahead of it and is not one value on every outer trip, where the lanes take turns |
| `apiece` | `bool` | the lanes take turns and no vectors can be made of the prefix, so each lane makes its own scalars of it |
| `within` | `Part` | what a trip of the inner loop runs |
| `after` | `Part` | what the suffix runs |
| `clashes` | `std.collections.vector.Vector[Clash]` | the accesses a test ahead of the nest holds apart |
| `aligned` | `std.collections.map.Map[Instruction, u64]` | what the address of each load the lanes make ahead of their turns is proved to be aligned to, where the load states more |

### Reading

```mach
pub tag Reading: u8 {
    other;
    refused: mirl.target.remark.Cause;
    nest:    Nest;
}
```

what reading a loop as a nest found

| Case | Payload | |
| :--- | :--- | :--- |
| `other` |  | it is no nest of this shape |
| `refused` | `mirl.target.remark.Cause` | it is one, and this is why it may not run in lanes |
| `nest` | `Nest` | a nest that may |

### Work

```mach
pub rec Work {
    scalar: u64;
    vector: u64;
    own:    u64;
}
```

the instructions of a part of a nest, over `COPIED` trips of it, as the unroller copies either form of the inner loop

| Field | Type | |
| :--- | :--- | :--- |
| `scalar` | `u64` | what each lane takes as scalar code, past `own` |
| `vector` | `u64` | what all lanes of a level take as vectors, past `own` |
| `own` | `u64` | what either form makes for all it runs at once: the values that are one or a step further on each lane, and the loop's own step, compare and branch |

### Level

```mach
pub rec Level {
    count:  u32;
    apiece: bool;
    before: Plan;
    within: Plan;
    after:  Plan;
    trip:   Work;
    around: Work;
}
```

a nest planned at one count of lanes

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | the lanes, one outer trip each |
| `apiece` | `bool` | each lane makes its own scalars of the prefix, and `before` is empty |
| `before` | `Plan` | the plan of the prefix |
| `within` | `Plan` | the plan of the inner trip |
| `after` | `Plan` | the plan of the suffix |
| `trip` | `Work` | what an inner trip takes |
| `around` | `Work` | what the prefix and the suffix take |

### Lanes

```mach
pub rec Lanes {
    count: u32;
    one:   Remap;
    made:  Made;
    twins: *std.collections.vector.Vector[Twin];
    heads: *std.collections.map.Map[Block, bool];
}
```

the values of one level as it is emitted

| Field | Type | |
| :--- | :--- | :--- |
| `count` | `u32` | its lanes |
| `one` | `Remap` | the first lane's scalar of each value that is one or steps by lane |
| `made` | `Made` | the vector of each value that has one |
| `twins` | `*std.collections.vector.Vector[Twin]` | each access of the nest and its copies in the level |
| `heads` | `*std.collections.map.Map[Block, bool]` | the headers of the levels' inner loops |

