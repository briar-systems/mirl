[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **allocate**

# mirl.machine.alloc.allocate

linear scan register allocation of a machine function

allocation runs in rounds. each round builds its virtual form from the
input and the plan, computes the form's liveness and scans it. a round that
spills a bundle or gives a half a value of its own adds that to the plan:
a spilled virtual register of the input is carried in pieces from then on,
a spilled piece gives every read of its run a reload of its own, and a half
given its own value keeps it. the plan only grows and every round that does
not settle adds to it, or starts it over with more that stands
(`plan.restart`), so the rounds end. the round that settles is
rewritten under its assignment, and in a checked compilation the checker
proves the result, so a wrong assignment is a refusal and never a
miscompile. in an optimised compilation the value map first finds the
copies, spills and reloads whose destination already holds a value their
source holds, and the rewrite leaves them out (`mirl.machine.alloc.value`),
which the checker proves by a rule of its own (`mirl.machine.alloc.contents`).
in any compilation the map gives each value binding record of the input the
place that holds its value where it stands, or nothing where none does.

a value that is a pure function of the frame pointer and constants is never
stored: every write of it a slot address, or an instruction that writes it
as another such value plus a number and nothing else (x86 lea, aarch64 add
of an immediate, risc-v addi, as masc's offset relation states them), so
each value names one slot and displacement (`mirl.machine.alloc.remade`).
one carried in pieces is made again, a slot address of that slot and
displacement, where its reload would stand, its writes left out and no slot
made for it. this is not rematerialisation of other values: a frame address
alone is made again, so it never passes through memory and a slot whose
address stays in the registers stays private to the frame.

every round builds its form, liveness and scan in the storage of the
caller's scratch, in place of the last round's, so a round takes no storage
a round or an allocation before it already held. the input is never
changed. a refusal at any step leaves it as it was and the scratch of no
use until the next allocation, and an allocation hands back a new function,
which the caller puts in the input's place.

Source: [`src/machine/alloc/allocate.mach`](../../../../src/machine/alloc/allocate.mach)

Uses types from [`mirl.machine.alloc.check`](check.md), [`mirl.machine.alloc.live`](live.md), [`mirl.machine.alloc.rewrite`](rewrite.md), [`mirl.machine.alloc.scan`](scan.md), [`mirl.machine.alloc.spill`](spill.md), [`mirl.machine.alloc.value`](value.md), [`mirl.machine.tie`](../tie.md).

| Type | | |
| :--- | :--- | :--- |
| [`Scratch`](#scratch) | `rec` | the storage allocations work in, which the caller keeps across the functions it allocates so that every round fills storage it already holds |
| [`Request`](#request) | `rec` | what an allocation is given beside the function |
| [`Allocation`](#allocation) | `rec` | an allocated function |
| [`Error`](#error) | `tag` | why a function was not allocated |

| Functions | |
| :--- | :--- |
| [`scratch`](#scratch-1) | storage for allocations, holding none yet |
| [`scratch_dnit`](#scratch_dnit) | give back the storage of allocations |
| [`allocate`](#allocate) | allocate a function's virtual registers to the locations of its target |
| [`dnit`](#dnit) | give back an allocation's storage |

---

## Types

### Scratch

```mach
pub rec Scratch {
    plan:     Plan;
    clobbers: Lists[u32];
    known:    mirl.machine.alloc.live.Known;
    form:     mirl.machine.alloc.spill.Scratch;
    live:     mirl.machine.alloc.live.Scratch;
    liveness: Live;
    scan:     mirl.machine.alloc.scan.Scratch;
    result:   mirl.machine.alloc.scan.Result;
    pieces:   std.collections.vector.Vector[bool];
    joined:   std.collections.vector.Vector[bool];
    cuttable: std.collections.vector.Vector[bool];
    homed:    std.collections.vector.Vector[u32];
    stores:   std.collections.vector.Vector[u32];
    calls:    std.collections.vector.Vector[u64];
    trials:   std.collections.vector.Vector[mirl.machine.alloc.scan.Trial];
    tried:    std.collections.vector.Vector[u32];
    spans:    std.collections.vector.Vector[u64];
    keys:     std.collections.vector.Vector[u32];
    items:    std.collections.vector.Vector[u32];
    tie_of:   std.collections.vector.Vector[u32];
    fixed:    std.collections.vector.Vector[bool];
    chosen:   std.collections.vector.Vector[u32];
    operands: std.collections.vector.Vector[Operand];
}
```

the storage allocations work in, which the caller keeps across the
functions it allocates so that every round fills storage it already holds.
the plan, the clobbers and what is known are of the function being
allocated, made anew when an allocation begins. the form, the liveness and
the result are of its last round, each good until the next round makes it
again. the rest holds nothing between uses

| Field | Type | |
| :--- | :--- | :--- |
| `plan` | `Plan` | what the rounds have decided |
| `clobbers` | `Lists[u32]` | the input's clobber sets, grouped by instruction |
| `known` | `mirl.machine.alloc.live.Known` | what the first round knows for the rest |
| `form` | `mirl.machine.alloc.spill.Scratch` | the round's virtual form and the storage it is built in |
| `live` | `mirl.machine.alloc.live.Scratch` | the storage liveness works in |
| `liveness` | `Live` | the round's liveness of its form |
| `scan` | `mirl.machine.alloc.scan.Scratch` | the storage the scan works in |
| `result` | `mirl.machine.alloc.scan.Result` | what the round's scan decided |
| `pieces` | `std.collections.vector.Vector[bool]` | by virtual register of the form, whether it is a piece spilled |
| `joined` | `std.collections.vector.Vector[bool]` | by instruction of the form, whether it is a copy the fuse stage joins with the row beside it |
| `cuttable` | `std.collections.vector.Vector[bool]` | by virtual register of the form, whether it crosses only cold calls and may be cut at them: a whole value that admits a spill, or a loop range's value of its own not cut yet |
| `homed` | `std.collections.vector.Vector[u32]` | by virtual register of the form, the form's instruction of the input's store that keeps its home (`plan.home`), NONE for one of none |
| `stores` | `std.collections.vector.Vector[u32]` | by instruction of the input, the virtual register whose home it is the store of, NONE for any other |
| `calls` | `std.collections.vector.Vector[u64]` | the round's calls, each the def slot of its clobber mark over its instruction, ascending |
| `trials` | `std.collections.vector.Vector[mirl.machine.alloc.scan.Trial]` | the round's loop ranges to try for the values it spills |
| `tried` | `std.collections.vector.Vector[u32]` | each plan range's trial this round, NONE for none |
| `spans` | `std.collections.vector.Vector[u64]` | each loop's positions in the round's liveness, its first over the one past its last, NONE until asked |
| `keys` | `std.collections.vector.Vector[u32]` | each clobber's instruction |
| `items` | `std.collections.vector.Vector[u32]` | each clobber's set |
| `tie_of` | `std.collections.vector.Vector[u32]` | by instruction of the input, the index of its tie's choice among the request's, NONE for none |
| `fixed` | `std.collections.vector.Vector[bool]` | by choice, whether a round found no location for any of its options, so the tie stands as it is |
| `chosen` | `std.collections.vector.Vector[u32]` | by instruction of the round's form, the index of the choice the round chooses its form by, NONE for none |
| `operands` | `std.collections.vector.Vector[Operand]` | the operands of a form an instruction takes |

### Request

```mach
pub rec Request {
    scratch:   *Scratch;
    shape:     *Shape;
    at:        *Locations;
    context:   *masc.core.state.Context;
    module:    *Module;
    allowed:   *Allowed;
    effects:   *Effects;
    sizes:     *Sizes;
    prices:    *Prices;
    moves:     *Index;
    clobbers:  Clobbers;
    unspilled: Slice[Class];
    checked:   bool;
    optimized: bool;
    unset:     Slice[u32];
    pairs:     bool;
    standing:  Slice[u32];
    joinings:  Joinings;
    ties:      Slice[mirl.machine.tie.Choice];
}
```

what an allocation is given beside the function

| Field | Type | |
| :--- | :--- | :--- |
| `scratch` | `*Scratch` | the storage it works in, which no other allocation uses at once |
| `shape` | `*Shape` | the function's shape (`mirl.machine.shape`) |
| `at` | `*Locations` | the locations of the function's target |
| `context` | `*masc.core.state.Context` | the selection's context, under which masc's groupings, constraints and footprints are asked |
| `module` | `*Module` | the module the function is selected from, which states its globals (`remade.of`) |
| `allowed` | `*Allowed` | the locations the target lets the allocator assign, as a set |
| `effects` | `*Effects` | the effects of the function's instructions |
| `sizes` | `*Sizes` | the slot a spilled value of each class needs, by class key |
| `prices` | `*Prices` | what the target states making a constant costs (`cost.prices`) |
| `moves` | `*Index` | the set's moves, indexed for the selection and the locations, which name the register a copy moves its value through |
| `clobbers` | `Clobbers` | the sets of locations instructions leave undefined beyond their rows, as a calling convention states them at its calls |
| `unspilled` | `Slice[Class]` | the classes whose policy never spills a value, as a flags class |
| `checked` | `bool` | whether the checker proves the result |
| `optimized` | `bool` | whether copies whose places hold one value are dropped and a value only read in a loop may hold a range of its own there (`plan.reset`) |
| `unset` | `Slice[u32]` | the locations that hold no value at the function's entry, ascending (`allowed.unset`) |
| `pairs` | `bool` | whether the frame saves registers two by two (`mirl.machine.frame.pairs`) |
| `standing` | `Slice[u32]` | the locations of the registers the frame saves whatever is allocated (`mirl.machine.frame.standing`) |
| `joinings` | `Joinings` | the joinings the function is fused by after allocation (`mirl.machine.fuse`) |
| `ties` | `Slice[mirl.machine.tie.Choice]` | the forms the function's tied instructions may take beside the ones they stand in, which allocation chooses among by the locations it gives (`mirl.machine.tie`) |

### Allocation

```mach
pub rec Allocation {
    function: Function;
    spills:   std.collections.vector.Vector[Slot];
    used:     std.collections.vector.Vector[u32];
    origins:  std.collections.vector.Vector[u32];
    rounds:   u32;
    shared:   std.collections.vector.Vector[Slot];
}
```

an allocated function

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function, every operand a location, the input's slots first |
| `spills` | `std.collections.vector.Vector[Slot]` | the slots made for values in pieces that a spill or reload kept names, ascending |
| `used` | `std.collections.vector.Vector[u32]` | the locations assigned, with every register a list's value covers from its location, ascending |
| `origins` | `std.collections.vector.Vector[u32]` | each instruction's instruction of the input, spill.NONE for one the allocator inserted |
| `rounds` | `u32` | how many rounds the allocation took |
| `shared` | `std.collections.vector.Vector[Slot]` | the slots that share another slot's storage, ascending, which nothing names and the frame lays out none of (`mirl.machine.frame.share`), filled by the caller |

### Error

```mach
pub tag Error: u8 {
    alloc: std.allocator.Error;
    foreign;
    clobber:     Clobber;
    form:        mirl.machine.alloc.spill.Error;
    live:        mirl.machine.alloc.live.Error;
    scan:        mirl.machine.alloc.scan.Error;
    rewrite:     mirl.machine.alloc.rewrite.Error;
    check:       mirl.machine.alloc.check.Error;
    unspillable: Virtual;
    value:       mirl.machine.alloc.value.Error;
}
```

why a function was not allocated

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `foreign` |  | the locations or the selection's view are of another register file than the function's |
| `clobber` | `Clobber` | a clobber naming an instruction the function or a set the clobbers do not have |
| `form` | `mirl.machine.alloc.spill.Error` | a round's virtual form was not built |
| `live` | `mirl.machine.alloc.live.Error` | a round's liveness was refused |
| `scan` | `mirl.machine.alloc.scan.Error` | a round's scan was refused |
| `rewrite` | `mirl.machine.alloc.rewrite.Error` | the rewrite was refused |
| `check` | `mirl.machine.alloc.check.Error` | the checker refused the result of a checked allocation |
| `unspillable` | `Virtual` | a value of a class whose policy never spills it that the round would carry in pieces |
| `value` | `mirl.machine.alloc.value.Error` | the value map refused the search for copies to drop |

## Functions

### scratch

```mach
pub fun scratch(a: *std.allocator.Allocator) Scratch
```

storage for allocations, holding none yet

### scratch_dnit

```mach
pub fun scratch_dnit(s: *Scratch) err[std.allocator.Error]
```

give back the storage of allocations

### allocate

```mach
pub fun allocate(a: *std.allocator.Allocator, f: *Function, r: Request) res[Allocation, Error]
```

allocate a function's virtual registers to the locations of its target

| Parameter | |
| :--- | :--- |
| `a` | the allocator the allocation takes |
| `f` | the function, unchanged whatever the outcome |
| `r` | the locations, the allowed set and the clobbers |
| **returns** | the allocated function, or why it was not allocated |

### dnit

```mach
pub fun dnit(x: *Allocation) err[std.allocator.Error]
```

give back an allocation's storage

