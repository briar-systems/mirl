[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **order**

# mirl.opt.pack.order

whether a group's accesses may move to where its vector ones are made

Source: [`src/opt/pack/order.mach`](../../../../src/opt/pack/order.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`member`](#member) | whether an instruction is one the group stands for |
| [`quiet`](#quiet) | whether instruction `i` neither traps nor leaves its block another way, so a store moved past it happens wherever it happened: an operation that may run anywhere, or a plain load, which faults on no address a program reads |
| [`rank`](#rank) | number the instructions of block `at` in its order, which a group taken of it keeps among those left, the numbers of what it moves with it (`mirl.opt.pack.late.pass`) |
| [`first_of`](#first_of) | the instruction of the group that stands first in its block of opcode `code`, NO_INSTRUCTION where it holds none |
| [`last_of`](#last_of) | the instruction of the group that stands last in its block of opcode `code`, NO_INSTRUCTION where it holds none |
| [`marked`](#marked) | whether an instruction goes past the group's last root (`mirl.opt.pack.late`) |
| [`movable`](#movable) | whether the group's stores may move to its last root and its loads to instruction `loaded`: walking the block from the group's first access, each access of the group is open from where it stands to where it moves, and every instruction met before the last root is checked against each open one, but one that goes past the last root itself and so stays behind every access of the group (doc/analysis/pack.md) |

---

## Functions

### member

```mach
pub fun member(w: *Work, i: Instruction) bool
```

whether an instruction is one the group stands for

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding what the group took |
| `i` | the instruction |
| **returns** | whether it is |

### quiet

```mach
pub fun quiet(w: *Work, i: Instruction) bool
```

whether instruction `i` neither traps nor leaves its block another way, so a store moved past it happens wherever it
happened: an operation that may run anywhere, or a plain load, which faults on no address a program reads

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `i` | the instruction |
| **returns** | whether it does neither |

### rank

```mach
pub fun rank(w: *Work, at: Block) err[mirl.pass.refusal.Error]
```

number the instructions of block `at` in its order, which a group taken of it keeps among those left, the numbers of
what it moves with it (`mirl.opt.pack.late.pass`)

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `at` | the block |
| **returns** | ok, or the allocator's refusal |

### first_of

```mach
pub fun first_of(w: *Work, code: Opcode) Instruction
```

the instruction of the group that stands first in its block of opcode `code`, NO_INSTRUCTION where it holds none

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding what the group took of the block `rank` numbered |
| `code` | the opcode |
| **returns** | the instruction |

### last_of

```mach
pub fun last_of(w: *Work, code: Opcode) Instruction
```

the instruction of the group that stands last in its block of opcode `code`, NO_INSTRUCTION where it holds none

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding what the group took of the block `rank` numbered |
| `code` | the opcode |
| **returns** | the instruction |

### marked

```mach
pub fun marked(w: *Work, i: Instruction) bool
```

whether an instruction goes past the group's last root (`mirl.opt.pack.late`)

### movable

```mach
pub fun movable(w: *Work, loaded: Instruction, last: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether the group's stores may move to its last root and its loads to instruction `loaded`: walking the block from
the group's first access, each access of the group is open from where it stands to where it moves, and every
instruction met before the last root is checked against each open one, but one that goes past the last root itself
and so stays behind every access of the group (doc/analysis/pack.md)

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding what the group took |
| `loaded` | where the group's loads move, one of them or the last root |
| `last` | the group's last root |
| **returns** | whether they may, or why the memory analysis refused |

