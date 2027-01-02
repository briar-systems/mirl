[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **model**

# mirl.machine.alloc.scan.model

what one scan works on: the records a round's scan reads and fills, the storage it keeps across rounds, the view
of that storage one scan works through (`Scan`), and the questions every part of the scan asks of a bundle
(doc/machine/scan.md)

Source: [`src/machine/alloc/scan/model.mach`](../../../../../src/machine/alloc/scan/model.mach)

Uses types from [`mirl.machine.alloc.location`](../location.md), [`mirl.machine.alloc.remade`](../remade.md), [`mirl.machine.tie`](../../tie.md).

| Type | | |
| :--- | :--- | :--- |
| [`Asked`](#asked) | `rec` | a row of an instruction whose constraints or grouping a bundle's locations are asked against |
| [`Half`](#half) | `rec` | one half of an operand of an instruction of the form |
| [`Stuck`](#stuck) | `rec` | a bundle no location can hold, which cannot be split |
| [`Error`](#error) | `tag` | why a round was refused |
| [`Formed`](#formed) | `rec` | a form the round chose for an instruction whose tie is a choice (`mirl.machine.tie`) |
| [`Option`](#option) | `rec` | one form a destination whose tie is a choice may be placed by: the location of the register the form ties |
| [`Result`](#result) | `rec` | what a round decided |
| [`Trial`](#trial) | `rec` | a loop range tried in the round that spills the value carrying it there, which takes only a free location and never evicts, since it stands for a value the next round may not make: the carrier's segments within the loop's positions, placed as a bundle of its own once the carrier's bundle is spilled and the trial around it, if any, found no location |
| [`Room`](#room) | `rec` | the operands and values breach derives for one row, kept for the whole scan rather than made afresh for every row it asks |
| [`Weighed`](#weighed) | `rec` | a preserved register a round may give up |
| [`Scratch`](#scratch) | `rec` | the storage the scans of an allocation's rounds work in, which the caller keeps across rounds and functions |
| [`Spot`](#spot) | `rec` | a location a placed bundle of a preference group holds |
| [`Hint`](#hint) | `rec` | a location copies of a bundle's members name |
| [`Scan`](#scan) | `rec` | one scan: what it reads, the result it fills and the tables of the scratch it works in |

| Functions | |
| :--- | :--- |
| [`alloc_err`](#alloc_err) | the scan's refusal for the allocator's |
| [`pushed`](#pushed) | the outcome of a push as the scan's |
| [`bundles`](#bundles) | the number of bundles of a scan, its tie unions and its trials, known once they are formed |
| [`members`](#members) | the virtual registers of a bundle |
| [`serves`](#serves) | whether a use of a member of a bundle is one the bundle's location serves |
| [`segments`](#segments) | the segments of a bundle, sorted, the touching merged |
| [`ahead`](#ahead) | the segments of a bundle from its cursor on, those not yet behind the walk |
| [`entry`](#entry) | a heap or order key: a position over a bundle, so keys order by position and then by bundle |
| [`holding`](#holding) | whether a bundle holds the location it was placed at |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no location, bundle or virtual register |
| `CLASH` | `u32` | `0xfffffffe` | the pin of a bundle whose members are pinned to different locations |
| `WAITING` | `u8` | `0` | the state of a bundle in the walk, a table: waiting to be placed, active at its location over the current position, inactive there in a hole of its segments, handled once its last segment ended, and spilled, evicted or split, which holds nothing for the rest of the round |
| `ACTIVE` | `u8` | `1` |  |
| `INACTIVE` | `u8` | `2` |  |
| `HANDLED` | `u8` | `3` |  |
| `SPILLED` | `u8` | `4` |  |
| `INLINE` | `u32` | `0xffff_ffff` | the row an `Asked` names for an inline block, whose operands are asked to lie within the registers masc settled them at (`constraint.inline_unreached`) |

## Types

### Asked

```mach
pub rec Asked {
    instruction: u32;
    row:         u32;
}
```

a row of an instruction whose constraints or grouping a bundle's locations are asked against

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `u32` | the instruction |
| `row` | `u32` | the row, among those it stands for, INLINE for an inline block |

### Half

```mach
pub rec Half {
    instruction: Instruction;
    operand:     u32;
    write:       bool;
}
```

one half of an operand of an instruction of the form

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `operand` | `u32` | the operand position |
| `write` | `bool` | the write, or else the read |

### Stuck

```mach
pub rec Stuck {
    virtual:  Virtual;
    position: u32;
}
```

a bundle no location can hold, which cannot be split

| Field | Type | |
| :--- | :--- | :--- |
| `virtual` | `Virtual` | its first member |
| `position` | `u32` | its first position |

### Error

```mach
pub tag Error: u8 {
    alloc:       std.allocator.Error;
    pinned:      Site;
    stuck:       Stuck;
    unlocated:   mirl.machine.alloc.location.Unlocated;
    constrained: Constrained;
    grouped:     Virtual;
}
```

why a round was refused

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `pinned` | `Site` | an operand pinned to a location the target does not let the allocator assign |
| `stuck` | `Stuck` | a bundle no location can hold and no split can help |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register a copy names that the locations refused, and why |
| `constrained` | `Constrained` | a bundle no location of its class stands at, by the instruction its first location breaks and the breach |
| `grouped` | `Virtual` | a value of a list's registers that the round would carry other than whole in one location, which no copy, spill or reload carries |

### Formed

```mach
pub rec Formed {
    instruction: Instruction;
    choice:      u32;
    form:        u32;
}
```

a form the round chose for an instruction whose tie is a choice (`mirl.machine.tie`)

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction of the form |
| `choice` | `u32` | its choice, by index |
| `form` | `u32` | the form it takes, never the one it stands in |

### Option

```mach
pub rec Option {
    dest:        u32;
    instruction: Instruction;
    choice:      u32;
    form:        u32;
    source:      u32;
}
```

one form a destination whose tie is a choice may be placed by: the location of the register the form ties

| Field | Type | |
| :--- | :--- | :--- |
| `dest` | `u32` | the destination, a virtual register its instruction alone writes |
| `instruction` | `Instruction` | the instruction |
| `choice` | `u32` | its choice, by index |
| `form` | `u32` | the form |
| `source` | `u32` | the virtual register the form ties, which never meets the destination |

### Result

```mach
pub rec Result {
    locations: std.collections.vector.Vector[u32];
    spilled:   std.collections.vector.Vector[u32];
    own:       std.collections.vector.Vector[Half];
    dead:      std.collections.vector.Vector[u32];
    forms:     std.collections.vector.Vector[Formed];
    retie:     std.collections.vector.Vector[u32];
    closed:    bool;
}
```

what a round decided

| Field | Type | |
| :--- | :--- | :--- |
| `locations` | `std.collections.vector.Vector[u32]` | each virtual register's location, NONE when it holds none |
| `spilled` | `std.collections.vector.Vector[u32]` | the virtual registers to carry in pieces, ascending |
| `own` | `std.collections.vector.Vector[Half]` | the halves to give a value of their own |
| `dead` | `std.collections.vector.Vector[u32]` | the plan's loop ranges whose trial found no location |
| `forms` | `std.collections.vector.Vector[Formed]` | the instructions whose tie is a choice that take another form than the one they stand in |
| `retie` | `std.collections.vector.Vector[u32]` | the choices whose destination took none of its options' locations, which the next round ties as they stand |
| `closed` | `bool` | whether the round placed every value and what it spills are the values of preserved registers it gave up (`earn.close_saves`) |

### Trial

```mach
pub rec Trial {
    value: u32;
    from:  u32;
    to:    u32;
    range: u32;
    over:  u32;
    enter: u64;
}
```

a loop range tried in the round that spills the value carrying it there, which takes only a free location and never
evicts, since it stands for a value the next round may not make: the carrier's segments within the loop's
positions, placed as a bundle of its own once the carrier's bundle is spilled and the trial around it, if any, found
no location. so a range no location takes is refused with the spill and not a round later, and the ranges inside it
are tried in the same round

| Field | Type | |
| :--- | :--- | :--- |
| `value` | `u32` | the virtual register carrying the value across the loop this round, whole or a range's own around it |
| `from` | `u32` | the loop's first position |
| `to` | `u32` | the position past the loop's last |
| `range` | `u32` | the plan's range |
| `over` | `u32` | the trial of the nearest range around it the same carrier carries, NONE for none |
| `enter` | `u64` | how often the loop is entered, and so a value made or loaded ahead of it |

### Room

```mach
pub rec Room {
    stated: [mo.MAX_OPERANDS]Operand;
    held:   [mo.MAX_OPERANDS]Operand;
    values: [instruction.VALUES]masc.core.operand.Value;
}
```

the operands and values breach derives for one row, kept for the whole
scan rather than made afresh for every row it asks

| Field | Type | |
| :--- | :--- | :--- |
| `stated` | `[mo.MAX_OPERANDS]Operand` | a loop's step's operands |
| `held` | `[mo.MAX_OPERANDS]Operand` | the operands with the bundle and its neighbours at their locations |
| `values` | `[instruction.VALUES]masc.core.operand.Value` | the values masc reads of them |

### Weighed

```mach
pub rec Weighed {
    key:   u32;
    at:    u32;
    earns: u64;
}
```

a preserved register a round may give up

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u32` | its class key |
| `at` | `u32` | its location |
| `earns` | `u64` | what the values placed in it save over carrying them in pieces |

### Scratch

```mach
pub rec Scratch {
    parent:    std.collections.vector.Vector[u32];
    of:        std.collections.vector.Vector[u32];
    members:   Lists[u32];
    segs:      Lists[Segment];
    trial:     std.collections.vector.Vector[u32];
    failed:    std.collections.vector.Vector[bool];
    owned:     std.collections.vector.Vector[bool];
    clashed:   std.collections.vector.Vector[bool];
    ahead:     std.collections.vector.Vector[u64];
    lifted:    std.collections.vector.Vector[bool];
    weight:    std.collections.vector.Vector[u64];
    size:      std.collections.vector.Vector[u64];
    span:      std.collections.vector.Vector[u32];
    needs:     std.collections.vector.Vector[u64];
    marked:    std.collections.vector.Vector[bool];
    pin:       std.collections.vector.Vector[u32];
    minimal:   std.collections.vector.Vector[bool];
    mixed:     std.collections.vector.Vector[bool];
    order:     std.collections.vector.Vector[u64];
    loc:       std.collections.vector.Vector[u32];
    state:     std.collections.vector.Vector[u8];
    cursor:    std.collections.vector.Vector[u32];
    key:       std.collections.vector.Vector[u32];
    next:      std.collections.vector.Vector[u32];
    prev:      std.collections.vector.Vector[u32];
    actives:   std.collections.vector.Vector[u32];
    inactives: std.collections.vector.Vector[u32];
    busy:      std.collections.vector.Vector[u32];
    opened:    std.collections.vector.Vector[bool];
    earns:     std.collections.vector.Vector[u64];
    given:     std.collections.vector.Vector[u8];
    kept:      std.collections.vector.Vector[u32];
    weighed:   std.collections.vector.Vector[Weighed];
    prefer:    std.collections.vector.Vector[u32];
    placed:    std.collections.vector.Vector[u32];
    heads:     std.collections.vector.Vector[u32];
    listed:    std.collections.vector.Vector[bool];
    spots:     std.collections.vector.Vector[Spot];
    firsts:    std.collections.vector.Vector[u32];
    hints:     std.collections.vector.Vector[Hint];
    claims:    Lists[u64];
    wants:     Lists[u32];
    kin:       Lists[u32];
    shut:      std.collections.vector.Vector[u64];
    seen:      std.collections.vector.Vector[u64];
    kkeys:     std.collections.vector.Vector[u32];
    kvals:     std.collections.vector.Vector[u32];
    ckeys:     std.collections.vector.Vector[u32];
    cvals:     std.collections.vector.Vector[u64];
    gkeys:     std.collections.vector.Vector[u32];
    rising:    Heap[u64, Min];
    waking:    Heap[u64, Min];
    conflicts: std.collections.vector.Vector[u32];
    standing:  std.collections.vector.Vector[u8];
    asked:     std.collections.vector.Vector[Asked];
    named:     std.collections.vector.Vector[u32];
    mkeys:     std.collections.vector.Vector[u32];
    mvals:     std.collections.vector.Vector[u32];
    skeys:     std.collections.vector.Vector[u32];
    svals:     std.collections.vector.Vector[Segment];
    grouped:   Lists[Segment];
    pending:   std.collections.vector.Vector[u32];
    options:   std.collections.vector.Vector[Option];
}
```

the storage the scans of an allocation's rounds work in, which the caller
keeps across rounds and functions. it holds nothing from one scan to the
next: each empties every table it takes

| Field | Type | |
| :--- | :--- | :--- |
| `parent` | `std.collections.vector.Vector[u32]` | each virtual register's parent among those its ties join |
| `of` | `std.collections.vector.Vector[u32]` | each virtual register's bundle |
| `members` | `Lists[u32]` | each bundle's members |
| `segs` | `Lists[Segment]` | each bundle's segments, sorted with the touching merged |
| `trial` | `std.collections.vector.Vector[u32]` | each bundle's trial, NONE for a bundle of the form's values |
| `failed` | `std.collections.vector.Vector[bool]` | each trial, whether it found no location |
| `owned` | `std.collections.vector.Vector[bool]` | each virtual register, whether the round gave a half of it or tied to it a value of its own |
| `clashed` | `std.collections.vector.Vector[bool]` | whether any two of a bundle's members meet |
| `ahead` | `std.collections.vector.Vector[u64]` | what each virtual register made again saves where it is made ahead of a loop in place of at each run of its reads in it (`bundle.lift_makings`) |
| `lifted` | `std.collections.vector.Vector[bool]` | each trial, whether its loop or one around it is one of those |
| `weight` | `std.collections.vector.Vector[u64]` | each bundle's weight |
| `size` | `std.collections.vector.Vector[u64]` | the positions each bundle covers |
| `span` | `std.collections.vector.Vector[u32]` | each bundle's span |
| `needs` | `std.collections.vector.Vector[u64]` | the low bits of its register each bundle's values have to find again after a call, 0 for the whole of it (`live.needed`) |
| `marked` | `std.collections.vector.Vector[bool]` | whether a bundle is listed as a conflict |
| `pin` | `std.collections.vector.Vector[u32]` | each bundle's pin, NONE for none and CLASH for several |
| `minimal` | `std.collections.vector.Vector[bool]` | whether a bundle's members each live only beside one instruction, so giving it up frees no location |
| `mixed` | `std.collections.vector.Vector[bool]` | whether a bundle holds members of more than one class |
| `order` | `std.collections.vector.Vector[u64]` | the bundles in start order, each its start over its number |
| `loc` | `std.collections.vector.Vector[u32]` | each bundle's location |
| `state` | `std.collections.vector.Vector[u8]` | each bundle's state |
| `cursor` | `std.collections.vector.Vector[u32]` | each bundle's current segment |
| `key` | `std.collections.vector.Vector[u32]` | the position each bundle's entry in a heap is keyed by |
| `next` | `std.collections.vector.Vector[u32]` | the next bundle on a location's list |
| `prev` | `std.collections.vector.Vector[u32]` | the bundle before on a location's list |
| `actives` | `std.collections.vector.Vector[u32]` | each location's active bundles, as a list |
| `inactives` | `std.collections.vector.Vector[u32]` | each location's inactive bundles, as a list |
| `busy` | `std.collections.vector.Vector[u32]` | how many active bundles hold storage each location shares |
| `opened` | `std.collections.vector.Vector[bool]` | each location, whether it is a preserved register the round has already placed a bundle sharing its storage in, so the frame saves it whatever else the round places there |
| `earns` | `std.collections.vector.Vector[u64]` | by location, what the values placed in a preserved register save over carrying them in pieces (`earn`) |
| `given` | `std.collections.vector.Vector[u8]` | by location, how the round leaves a preserved register (`earn.UNUSED`, `earn.OFFERED`, `earn.HELD`) |
| `kept` | `std.collections.vector.Vector[u32]` | by class key, how many registers of the class the frame saves |
| `weighed` | `std.collections.vector.Vector[Weighed]` | the preserved registers that may be given up, by class key and then by what they save |
| `prefer` | `std.collections.vector.Vector[u32]` | each bundle's parent in the union of its preference group |
| `placed` | `std.collections.vector.Vector[u32]` | the next bundle of its group the round placed, as a list from the group's root |
| `heads` | `std.collections.vector.Vector[u32]` | each group root's list of placed bundles |
| `listed` | `std.collections.vector.Vector[bool]` | each bundle, whether it is on its group's list |
| `spots` | `std.collections.vector.Vector[Spot]` | the locations placed bundles of a group hold, each with the heaviest weight of one there, as lists from `firsts` |
| `firsts` | `std.collections.vector.Vector[u32]` | each group root's first spot, NONE for none |
| `hints` | `std.collections.vector.Vector[Hint]` | the locations the copies of a bundle being placed name |
| `claims` | `Lists[u64]` | each location's bundles a copy of whose members names it as a register, as a call's arguments and a return's value do, each its start over its number, ascending |
| `wants` | `Lists[u32]` | each preference group root's claimed locations, its members' claims |
| `kin` | `Lists[u32]` | each preference group root's bundles |
| `shut` | `std.collections.vector.Vector[u64]` | each preference group root's bits, by location, of the locations held over some bundle of the group, valid where `seen` is set |
| `seen` | `std.collections.vector.Vector[u64]` | each preference group root's bits, by location, of the locations `shut` has read |
| `kkeys` | `std.collections.vector.Vector[u32]` | each bundle's group root, as keys |
| `kvals` | `std.collections.vector.Vector[u32]` | the bundles |
| `ckeys` | `std.collections.vector.Vector[u32]` | each claim's location, as keys |
| `cvals` | `std.collections.vector.Vector[u64]` | each claim's bundle, its start over its number |
| `gkeys` | `std.collections.vector.Vector[u32]` | each claim's group root, as keys |
| `rising` | `Heap[u64, Min]` | the active bundles by the end of their current segment |
| `waking` | `Heap[u64, Min]` | the inactive bundles by the start of their next segment |
| `conflicts` | `std.collections.vector.Vector[u32]` | the bundles a placement would meet |
| `standing` | `std.collections.vector.Vector[u8]` | what place knows of each candidate location |
| `asked` | `std.collections.vector.Vector[Asked]` | the rows a bundle's locations are asked against |
| `named` | `std.collections.vector.Vector[u32]` | each union's bundle, by its root |
| `mkeys` | `std.collections.vector.Vector[u32]` | each virtual register's bundle, as keys |
| `mvals` | `std.collections.vector.Vector[u32]` | the virtual registers |
| `skeys` | `std.collections.vector.Vector[u32]` | each segment's bundle, as keys |
| `svals` | `std.collections.vector.Vector[Segment]` | the segments |
| `grouped` | `Lists[Segment]` | the segments grouped by bundle, unsorted |
| `pending` | `std.collections.vector.Vector[u32]` | each virtual register, the first of its options when it is a destination whose tie the walk chooses, NONE for any other |
| `options` | `std.collections.vector.Vector[Option]` | the options of those destinations, each one's together |

### Spot

```mach
pub rec Spot {
    at:     u32;
    weight: u64;
    next:   u32;
}
```

a location a placed bundle of a preference group holds

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the location, NONE once no placed bundle of the group holds it |
| `weight` | `u64` | the heaviest weight of a placed bundle of the group there |
| `next` | `u32` | the group's next spot, NONE for none |

### Hint

```mach
pub rec Hint {
    at:     u32;
    weight: u64;
    first:  u32;
}
```

a location copies of a bundle's members name

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `u32` | the location |
| `weight` | `u64` | the weight of every such copy naming it, summed |
| `first` | `u32` | the earliest position of one |

### Scan

```mach
pub rec Scan {
    f:         *Function;
    ctx:       *masc.core.state.Context;
    l:         *Live;
    at:        *Locations;
    allowed:   *Allowed;
    kinds:     Slice[u8];
    origin:    Slice[u32];
    remade:    Slice[mirl.machine.alloc.remade.Made];
    making:    Slice[u64];
    stored:    Slice[u32];
    save:      u64;
    pairs:     bool;
    paired:    Slice[bool];
    framed:    Slice[u32];
    never:     Slice[Class];
    out:       *Result;
    w:         *Scratch;
    parent:    *std.collections.vector.Vector[u32];
    of:        *std.collections.vector.Vector[u32];
    members:   *Lists[u32];
    segs:      *Lists[Segment];
    trials:    Slice[Trial];
    cuts:      Slice[bool];
    joined:    Slice[bool];
    ties:      Slice[mirl.machine.tie.Choice];
    chosen:    Slice[u32];
    pending:   *std.collections.vector.Vector[u32];
    options:   *std.collections.vector.Vector[Option];
    trial:     *std.collections.vector.Vector[u32];
    failed:    *std.collections.vector.Vector[bool];
    owned:     *std.collections.vector.Vector[bool];
    clashed:   *std.collections.vector.Vector[bool];
    ahead:     *std.collections.vector.Vector[u64];
    lifted:    *std.collections.vector.Vector[bool];
    weight:    *std.collections.vector.Vector[u64];
    size:      *std.collections.vector.Vector[u64];
    span:      *std.collections.vector.Vector[u32];
    needs:     *std.collections.vector.Vector[u64];
    widest:    u32;
    marked:    *std.collections.vector.Vector[bool];
    pin:       *std.collections.vector.Vector[u32];
    minimal:   *std.collections.vector.Vector[bool];
    mixed:     *std.collections.vector.Vector[bool];
    order:     *std.collections.vector.Vector[u64];
    loc:       *std.collections.vector.Vector[u32];
    state:     *std.collections.vector.Vector[u8];
    cursor:    *std.collections.vector.Vector[u32];
    key:       *std.collections.vector.Vector[u32];
    next:      *std.collections.vector.Vector[u32];
    prev:      *std.collections.vector.Vector[u32];
    actives:   *std.collections.vector.Vector[u32];
    inactives: *std.collections.vector.Vector[u32];
    busy:      *std.collections.vector.Vector[u32];
    opened:    *std.collections.vector.Vector[bool];
    earns:     *std.collections.vector.Vector[u64];
    given:     *std.collections.vector.Vector[u8];
    kept:      *std.collections.vector.Vector[u32];
    weighed:   *std.collections.vector.Vector[Weighed];
    prefer:    *std.collections.vector.Vector[u32];
    placed:    *std.collections.vector.Vector[u32];
    heads:     *std.collections.vector.Vector[u32];
    listed:    *std.collections.vector.Vector[bool];
    spots:     *std.collections.vector.Vector[Spot];
    firsts:    *std.collections.vector.Vector[u32];
    hints:     *std.collections.vector.Vector[Hint];
    claims:    *Lists[u64];
    wants:     *Lists[u32];
    kin:       *Lists[u32];
    shut:      *std.collections.vector.Vector[u64];
    seen:      *std.collections.vector.Vector[u64];
    rising:    *Heap[u64, Min];
    waking:    *Heap[u64, Min];
    conflicts: *std.collections.vector.Vector[u32];
    standing:  *std.collections.vector.Vector[u8];
    asked:     *std.collections.vector.Vector[Asked];
    room:      *Room;
}
```

one scan: what it reads, the result it fills and the tables of the scratch it works in

## Functions

### alloc_err

```mach
pub fun alloc_err(e: std.allocator.Error) err[Error]
```

the scan's refusal for the allocator's

| Parameter | |
| :--- | :--- |
| `e` | the allocator's refusal |
| **returns** | it, as the scan's error |

### pushed

```mach
pub fun pushed(r: res[usize, std.allocator.Error]) err[Error]
```

the outcome of a push as the scan's

| Parameter | |
| :--- | :--- |
| `r` | what the push answered |
| **returns** | ok, or the allocator's refusal as the scan's |

### bundles

```mach
pub fun bundles(s: *Scan) u32
```

the number of bundles of a scan, its tie unions and its trials, known once they are formed

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| **returns** | the count |

### members

```mach
pub fun members(s: *Scan, b: u32) Slice[u32]
```

the virtual registers of a bundle

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| **returns** | its members, a trial's bundle its carrier alone |

### serves

```mach
pub fun serves(s: *Scan, b: u32, u: Use) bool
```

whether a use of a member of a bundle is one the bundle's location serves

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| `u` | the use |
| **returns** | true for every use of a bundle of the form's values, and for one within the loop of a trial's |

### segments

```mach
pub fun segments(s: *Scan, b: u32) Slice[Segment]
```

the segments of a bundle, sorted, the touching merged

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| **returns** | its segments |

### ahead

```mach
pub fun ahead(s: *Scan, b: u32) Slice[Segment]
```

the segments of a bundle from its cursor on, those not yet behind the walk

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| **returns** | its segments from its cursor on |

### entry

```mach
pub fun entry(position: u32, b: u32) u64
```

a heap or order key: a position over a bundle, so keys order by position and then by bundle

| Parameter | |
| :--- | :--- |
| `position` | the position, in the high 32 bits |
| `b` | the bundle, in the low |
| **returns** | the key |

### holding

```mach
pub fun holding(s: *Scan, w: u32) bool
```

whether a bundle holds the location it was placed at

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `w` | the bundle |
| **returns** | whether it is active, inactive or handled |

