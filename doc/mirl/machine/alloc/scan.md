[mirl](../../README.md) / [machine](../README.md) / [alloc](README.md) / **scan**

# mirl.machine.alloc.scan

the linear scan of one round of the allocator over the live intervals of its virtual form (`mirl.machine.alloc.allocate`
runs the rounds): `run` gives each bundle of virtual registers a location, or reports what the next round's form
must change, the spills and the halves given a value of their own. the scan's parts sit below it: the bundles
(`bundle`), the active and inactive sets (`sets`), the questions asked of a candidate location (`candidate`), the
locations a bundle prefers (`prefer`) and the walk that places every bundle (`place`), all working on the records of
`model`. the design is in doc/machine/scan.md

Source: [`src/machine/alloc/scan.mach`](../../../../src/machine/alloc/scan.mach)

Uses types from [`mirl.machine.alloc.remade`](remade.md), [`mirl.machine.tie`](../tie.md).

| Functions | |
| :--- | :--- |
| [`run`](#run) | one round's scan over a virtual form |
| [`settled`](#settled) | whether a round's assignment stands, with nothing spilled, no half given a value of its own and no tie whose choice found no location left to tie as it stands |
| [`init`](#init) | a result of no round, holding no storage, for `run` to fill |
| [`dnit`](#dnit) | give back a result's storage |
| [`scratch`](#scratch) | storage for scans, holding none yet, kept across rounds so each round reuses what the one before grew |
| [`scratch_dnit`](#scratch_dnit) | give back the storage of scans |

---

## Functions

### run

```mach
pub fun run(w: *Scratch, out: *Result, f: *Function, ctx: *masc.core.state.Context, l: *Live, at: *Locations, allowed: *Allowed, kinds: Slice[u8], origin: Slice[u32], made: Slice[mirl.machine.alloc.remade.Made], making: Slice[u64], stored: Slice[u32], save: u64, pairs: bool, paired: Slice[bool], framed: Slice[u32], never: Slice[Class], trials: Slice[Trial], cuts: Slice[bool], joined: Slice[bool], ties: Slice[mirl.machine.tie.Choice], chosen: Slice[u32]) err[Error]
```

one round's scan over a virtual form

| Parameter | |
| :--- | :--- |
| `w` | the storage it works in |
| `out` | what the round decided, filled in place of what it held, of no use after a refusal |
| `f` | the virtual form |
| `ctx` | the context masc's groupings are asked under |
| `l` | its liveness |
| `at` | the locations of its target |
| `allowed` | the locations the target lets the allocator assign |
| `kinds` | each virtual register's kind, as the form states it |
| `origin` | the input's virtual register each virtual register carries the value of |
| `made` | what each virtual register of the input is made again from, as `remade.of` reads it |
| `making` | what making each such value once costs (`cost.making`) |
| `stored` | by virtual register of the form, the instruction of the input's store that keeps its home (`stored.homes`), so spilled it costs its reloads alone, NONE for one of none |
| `save` | the cost of the frame saving and restoring one preserved register (`cost.save`) |
| `pairs` | whether the frame saves registers two by two |
| `paired` | by class key, whether its code moves two registers of the class in one instruction (`spill.Sizes`) |
| `framed` | the locations of the registers the frame saves whatever is allocated |
| `never` | the classes whose policy never spills a value |
| `trials` | the loop splits to try for the values the round spills |
| `cuts` | by virtual register, whether it is eligible for a cut at cold calls: a whole value or a range's own |
| `joined` | by instruction, whether it is a copy the fuse stage joins with the row beside it, which hints nothing |
| `ties` | the forms the tied instructions of the input may take (`mirl.machine.tie`) |
| `chosen` | by instruction, the index of its choice among `ties` where the round chooses its form, NONE elsewhere |
| **returns** | ok, or why the round was refused |

### settled

```mach
pub fun settled(r: *Result) bool
```

whether a round's assignment stands, with nothing spilled, no half given a value of its own and no tie whose choice
found no location left to tie as it stands

| Parameter | |
| :--- | :--- |
| `r` | the round's result |
| **returns** | whether the allocator may stop at this round |

### init

```mach
pub fun init(a: *std.allocator.Allocator) Result
```

a result of no round, holding no storage, for `run` to fill

| Parameter | |
| :--- | :--- |
| `a` | the storage its lists grow in |
| **returns** | the result |

### dnit

```mach
pub fun dnit(r: *Result) err[std.allocator.Error]
```

give back a result's storage

| Parameter | |
| :--- | :--- |
| `r` | the result, of no use after |
| **returns** | ok, or the first refusal giving it back |

### scratch

```mach
pub fun scratch(a: *std.allocator.Allocator) Scratch
```

storage for scans, holding none yet, kept across rounds so each round reuses what the one before grew

| Parameter | |
| :--- | :--- |
| `a` | the storage its tables grow in |
| **returns** | the storage |

### scratch_dnit

```mach
pub fun scratch_dnit(w: *Scratch) err[std.allocator.Error]
```

give back the storage of scans

| Parameter | |
| :--- | :--- |
| `w` | the storage, of no use after |
| **returns** | ok, or the first refusal giving it back |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `NONE` | `val` | [`mirl.machine.alloc.scan.model.NONE`](scan/model.md#constants) | no location, bundle or virtual register |
| `Asked` | `rec` | [`mirl.machine.alloc.scan.model.Asked`](scan/model.md#asked) | a row of an instruction whose constraints or grouping a bundle's locations are asked against |
| `Half` | `rec` | [`mirl.machine.alloc.scan.model.Half`](scan/model.md#half) | one half of an operand of an instruction of the form |
| `Stuck` | `rec` | [`mirl.machine.alloc.scan.model.Stuck`](scan/model.md#stuck) | a bundle no location can hold, which cannot be split |
| `Error` | `tag` | [`mirl.machine.alloc.scan.model.Error`](scan/model.md#error) | why a round was refused |
| `Result` | `rec` | [`mirl.machine.alloc.scan.model.Result`](scan/model.md#result) | what a round decided |
| `Trial` | `rec` | [`mirl.machine.alloc.scan.model.Trial`](scan/model.md#trial) | a loop range tried in the round that spills the value carrying it there, which takes only a free location and never evicts, since it stands for a value the next round may not make: the carrier's segments within the loop's positions, placed as a bundle of its own once the carrier's bundle is spilled and the trial around it, if any, found no location |
| `Scratch` | `rec` | [`mirl.machine.alloc.scan.model.Scratch`](scan/model.md#scratch) | the storage the scans of an allocation's rounds work in, which the caller keeps across rounds and functions |
| `Formed` | `rec` | [`mirl.machine.alloc.scan.model.Formed`](scan/model.md#formed) | a form the round chose for an instruction whose tie is a choice (`mirl.machine.tie`) |

