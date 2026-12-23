[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **candidate**

# mirl.machine.alloc.scan.candidate

the questions the scan asks of a candidate location for a bundle: whether it is of the bundle's classes, free over
its interval, held by a value of the location's own, standing against the register constraints of the instructions
of its members, and whether it makes the frame save a preserved register

Source: [`src/machine/alloc/scan/candidate.mach`](../../../../../src/machine/alloc/scan/candidate.mach)

| Functions | |
| :--- | :--- |
| [`fits`](#fits) | whether a bundle's group fits from a location: the location is of every class its members are of, and so is every register after it its span covers, each one the target lets the allocator assign |
| [`held`](#held) | whether a location's own value, a clobber or another virtual register's pin holds storage a register of the bundle's group from the location shares, over the bundle |
| [`free`](#free) | whether a location is free for a bundle's group over its whole interval: no active bundle holds storage it shares, no inactive one holding such storage meets the bundle, and no value holds it (`held`) |
| [`ask_of`](#ask_of) | list the rows of the instructions of a bundle's members that have constraints or a grouping to ask, each instruction a member's uses name once, for `breach` and `stands` to ask |
| [`breach`](#breach) | the first instruction `ask_of` listed that would not stand against its row's constraints with a bundle at a location, every other operand at its bundle's location, at its pin while it has none, or not chosen yet |
| [`stands`](#stands) | whether every instruction of a bundle's members stands with the bundle at a location (`breach`) |
| [`saves`](#saves) | whether placing a bundle at a location would make the frame save a preserved register no bundle the round placed has made it save yet |
| [`open_saves`](#open_saves) | note every preserved register a placed bundle's group shares storage with as saved, so later bundles may take it at no cost |

---

## Functions

### fits

```mach
pub fun fits(s: *Scan, b: u32, at: u32, key: u32) bool
```

whether a bundle's group fits from a location: the location is of every class its members are of, and so is every
register after it its span covers, each one the target lets the allocator assign

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| `at` | the location |
| `key` | the key of the class of the bundle's first member (`mirl.machine.alloc.location.key`) |
| **returns** | whether it fits |

### held

```mach
pub fun held(s: *Scan, b: u32, at: u32) bool
```

whether a location's own value, a clobber or another virtual register's pin holds storage a register of the bundle's
group from the location shares, over the bundle

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| `at` | the location |
| **returns** | whether it is held |

### free

```mach
pub fun free(s: *Scan, b: u32, at: u32) bool
```

whether a location is free for a bundle's group over its whole interval: no active bundle holds storage it shares,
no inactive one holding such storage meets the bundle, and no value holds it (`held`)

| Parameter | |
| :--- | :--- |
| `s` | the scan, its sets at the bundle's start |
| `b` | the bundle |
| `at` | the location |
| **returns** | whether it is free |

### ask_of

```mach
pub fun ask_of(s: *Scan, b: u32) err[Error]
```

list the rows of the instructions of a bundle's members that have constraints or a grouping to ask, each instruction
a member's uses name once, for `breach` and `stands` to ask. a trial asks those of its loop alone, as its location
serves no other use of its carrier

| Parameter | |
| :--- | :--- |
| `s` | the scan, its list of rows replaced |
| `b` | the bundle |
| **returns** | ok, or the allocator's refusal |

### breach

```mach
pub fun breach(s: *Scan, b: u32, at: u32) opt[Constrained]
```

the first instruction `ask_of` listed that would not stand against its row's constraints with a bundle at a
location, every other operand at its bundle's location, at its pin while it has none, or not chosen yet

| Parameter | |
| :--- | :--- |
| `s` | the scan, `ask_of` run for the bundle |
| `b` | the bundle |
| `at` | the location |
| **returns** | the instruction and its breach, none where every one stands |

### stands

```mach
pub fun stands(s: *Scan, b: u32, at: u32) bool
```

whether every instruction of a bundle's members stands with the bundle at a location (`breach`)

| Parameter | |
| :--- | :--- |
| `s` | the scan, `ask_of` run for the bundle |
| `b` | the bundle |
| `at` | the location |
| **returns** | whether all stand |

### saves

```mach
pub fun saves(s: *Scan, b: u32, at: u32) bool
```

whether placing a bundle at a location would make the frame save a preserved register no bundle the round placed has
made it save yet

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| `at` | the location |
| **returns** | whether it would |

### open_saves

```mach
pub fun open_saves(s: *Scan, b: u32)
```

note every preserved register a placed bundle's group shares storage with as saved, so later bundles may take it
at no cost

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle, its location set |

