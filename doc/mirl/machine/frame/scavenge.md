[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **scavenge**

# mirl.machine.frame.scavenge

the scavenging of a scratch register where none is free

a move of the frame code at an offset it reaches only through a scratch
takes the registers its caller shows free. where too few are, registers of
a class holding the stack pointer's values the move names none of are each
saved to one of the frame's emergency slots before it, offered as its
scratches beside the free ones, and restored after it. an emergency slot
lies at a fixed offset the frame code reaches with no scratch, so its own
save and restore take none. the saves serve any other instruction that
takes a scratch register the same way, as the configuration state's
establishing instruction.

an emergency slot has a kind, the registers of a class alike in kind,
width and arity to one of its own (`class.alike`), and holds one of them.
a register borrowed through a slot of the stack pointer's kind is saved and
restored with no scratch. one of another kind, as a vector register of a
kind that scales, is saved and restored by the frame code under the free
scratches and, where too few are, registers of the stack pointer's kind
scavenged through its slots past those already holding one, so its own
save nests the stack pointer's kind inside it and never the reverse.

a frame reserves emergency slots only where it could need them: of the
stack pointer's kind, for each add, load or store of a slot the frame code
makes, the fewest scratches it takes less the registers liveness of the
allocated function shows free across it, and for each instruction whose
addresses based on a frame slot are formed apart a register to hold each and
the scratches the add of the place into one takes, less those free, and for each instruction stating
a configuration state the scratches its establishing instruction takes
less those free before it, the most of any. a parallel copy counts the
registers free across it less the most its own cycles may hold at once:
the lowering breaks a cycle by saving a pair's value in a free location
until that pair's move, and a pair is saved at most once, only when
another pair writes what it reads. a copy between two slots goes through a
free location, and where none is free borrows a register through
an emergency slot, its own loads and stores scavenging past it: between
two slots of fixed size a register of the stack pointer's kind, so it
counts that register and their scratches, and between two slots of scaled
size the first allowed register of another kind that holds the value, so
it counts one slot of that register's kind where no candidate of it is
free and, of the stack pointer's kind, the scratches its moves and its own
save and restore take.

Source: [`src/machine/frame/scavenge.mach`](../../../../src/machine/frame/scavenge.mach)

Uses types from [`mirl.machine.alloc.live`](../alloc/live.md), [`mirl.machine.alloc.location`](../alloc/location.md), [`mirl.machine.frame.code`](code.md), [`mirl.machine.frame.lay`](lay.md).

| Type | | |
| :--- | :--- | :--- |
| [`Need`](#need) | `rec` | what the reservation reads beside the plan |
| [`Error`](#error) | `tag` | why the emergency slots a frame needs were not counted |
| [`After`](#after) | `rec` | the liveness of an allocated function, which its function does not change as its frame is laid out again, made the first time a count reads it |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`apart`](#apart) | whether a register shares storage with none of some others |
| [`holding`](#holding) | how many of some registers are of a register's kind |
| [`room`](#room) | how many emergency slots of a frame hold a register of some kind |
| [`preserve`](#preserve) | registers of the stack pointer's kind saved to the frame's emergency slots of their kind, one each in order past a first, or restored from them |
| [`make`](#make) | make one move of the frame code under the scratches the emit offers, and where it makes none under them, under them and the fewest registers of a pool it scavenges through the frame's emergency slots of the stack pointer's kind |
| [`lend`](#lend) | a register borrowed through the frame's emergency slot of its kind past those its kind already holds, saved there or restored from there by the frame code under the scratches the emit offers and, where it reaches the slot only through more, registers of the stack pointer's kind scavenged through their own slots past those held and the one the register takes when it is of that kind |
| [`after`](#after-1) | no liveness made yet |
| [`after_dnit`](#after_dnit) | give back what an after holds |
| [`needed`](#needed) | the emergency slots a frame could need, by kind |
| [`merge`](#merge) | fold the emergency slots a frame needs into those it reserves, each kind the most of either |

---

## Types

### Need

```mach
pub rec Need {
    allowed:    Slice[Physical];
    pool:       Slice[masc.core.register.Id];
    configured: u32;
}
```

what the reservation reads beside the plan

| Field | Type | |
| :--- | :--- | :--- |
| `allowed` | `Slice[Physical]` | the locations the allocator was allowed to assign |
| `pool` | `Slice[masc.core.register.Id]` | the allowed registers of a class holding the stack pointer's values, in the order allowed |
| `configured` | `u32` | the scratch registers the instruction establishing a configuration state takes, 0 for a set with none |

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    live:      mirl.machine.alloc.live.Error;
    unlocated: mirl.machine.alloc.location.Unlocated;
}
```

why the emergency slots a frame needs were not counted

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `live` | `mirl.machine.alloc.live.Error` | liveness of the allocated function was refused |
| `unlocated` | `mirl.machine.alloc.location.Unlocated` | a register allowed or saved that the locations refused, and why |

### After

```mach
pub rec After {
    made: bool;
    live: Live;
}
```

the liveness of an allocated function, which its function does not change
as its frame is laid out again, made the first time a count reads it

| Field | Type | |
| :--- | :--- | :--- |
| `made` | `bool` | whether it is |
| `live` | `Live` | the liveness, once made |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### apart

```mach
pub fun apart(at: *Locations, r: masc.core.register.Id, others: Slice[masc.core.register.Id]) bool
```

whether a register shares storage with none of some others

| Parameter | |
| :--- | :--- |
| `at` | the locations of the target |
| `r` | the register |
| `others` | the others |
| **returns** | whether it shares storage with none |

### holding

```mach
pub fun holding(file: *masc.core.register.File, regs: Slice[masc.core.register.Id], r: masc.core.register.Id) usize
```

how many of some registers are of a register's kind

| Parameter | |
| :--- | :--- |
| `file` | the register file |
| `regs` | the registers, as those borrowed through emergency slots |
| `r` | the register |
| **returns** | how many share its kind |

### room

```mach
pub fun room(l: *Layout, file: *masc.core.register.File, r: masc.core.register.Id) usize
```

how many emergency slots of a frame hold a register of some kind

| Parameter | |
| :--- | :--- |
| `l` | the frame's layout |
| `file` | the register file |
| `r` | a register of the kind |
| **returns** | how many of its slots hold one |

### preserve

```mach
pub fun preserve(e: *Emit, l: *Layout, regs: Slice[masc.core.register.Id], first: usize, restore: bool) err[mirl.machine.frame.code.Error]
```

registers of the stack pointer's kind saved to the frame's emergency slots
of their kind, one each in order past a first, or restored from them. a save
or restore moves the register a move borrows, never the move's value, so it
carries neither the secret mark nor the statement of the move it serves

| Parameter | |
| :--- | :--- |
| `e` | where it appends, its scratches unread |
| `l` | the frame's layout, holding at least as many emergency slots of each register's kind past the first as registers of it |
| `regs` | the registers |
| `first` | the emergency slots of their kind already holding registers saved, those they take lying past them |
| `restore` | whether they are restored, else saved |
| **returns** | ok, or why the frame code made nothing |

### make

```mach
pub fun make(e: *Emit, s: Step, l: *Layout, held: Slice[masc.core.register.Id], at: *Locations, pool: Slice[masc.core.register.Id]) err[mirl.machine.frame.code.Error]
```

make one move of the frame code under the scratches the emit offers, and
where it makes none under them, under them and the fewest registers of a
pool it scavenges through the frame's emergency slots of the stack
pointer's kind

| Parameter | |
| :--- | :--- |
| `e` | where it appends, with the bound frame code and the free scratches |
| `s` | the move |
| `l` | the frame's layout, whose emergency slots bound the registers scavenged |
| `held` | the registers a caller already holds in emergency slots around this move, those scavenged taking slots of their kind past them |
| `at` | the locations of the target |
| `pool` | the registers it may scavenge, of a class holding the stack pointer's values, in the order it prefers them |
| **returns** | ok, or why the code made nothing under the scratches offered alone |

### lend

```mach
pub fun lend(e: *Emit, l: *Layout, r: masc.core.register.Id, held: Slice[masc.core.register.Id], restore: bool, at: *Locations, pool: Slice[masc.core.register.Id]) err[mirl.machine.frame.code.Error]
```

a register borrowed through the frame's emergency slot of its kind past
those its kind already holds, saved there or restored from there by the
frame code under the scratches the emit offers and, where it reaches the
slot only through more, registers of the stack pointer's kind scavenged
through their own slots past those held and the one the register takes
when it is of that kind

| Parameter | |
| :--- | :--- |
| `e` | where it appends, with the bound frame code and the free scratches |
| `l` | the frame's layout |
| `r` | the register |
| `held` | the registers already borrowed, r not among them |
| `restore` | whether it is restored, else saved |
| `at` | the locations of the target |
| `pool` | the registers of the stack pointer's kind it may scavenge |
| **returns** | ok, or why the frame code made nothing |

### after

```mach
pub fun after() After
```

no liveness made yet

### after_dnit

```mach
pub fun after_dnit(x: *After)
```

give back what an after holds

### needed

```mach
pub fun needed(a: *std.allocator.Allocator, f: *Function, p: *Plan, c: *Admitted, r: mirl.machine.frame.lay.Request, n: Need, after: *After, out: *std.collections.vector.Vector[Bank]) err[Error]
```

the emergency slots a frame could need, by kind. of the stack pointer's
kind: at each instruction, the scratches its slot accesses, addresses and
established state take less the candidates the copy lowering and the
configuration offer free there, the allowed registers of a class that
holds the stack pointer's values a call clobbers or the frame saves, the
most at any. of another kind: one where a copy between two slots of scaled
size borrows a register of it and no candidate of its kind is free across
the copy. a parallel copy is counted as having those free less one for each
of its pairs the lowering may save to break a cycle (`cyclic`)

| Parameter | |
| :--- | :--- |
| `a` | the allocator the count takes |
| `f` | the allocated function the plan was laid out for |
| `p` | the plan |
| `c` | the target's frame code bound to the build's selection |
| `r` | the convention and locations |
| `n` | the allowed locations, the pool and the configuration's scratches |
| `after` | the liveness of the allocated function, made here the first time any count reads it |
| `out` | the banks, emptied first, the stack pointer's kind first, a kind needing none left out |
| **returns** | ok, or why the count was refused |

### merge

```mach
pub fun merge(reserve: *std.collections.vector.Vector[Bank], need: Slice[Bank], file: *masc.core.register.File) res[bool, Error]
```

fold the emergency slots a frame needs into those it reserves, each kind
the most of either

| Parameter | |
| :--- | :--- |
| `reserve` | the banks reserved, grown in place |
| `need` | the banks needed |
| `file` | the register file |
| **returns** | whether any bank grew, or the allocator's refusal |

