[mirl](../../README.md) / [opt](../README.md) / [pack](README.md) / **order**

# mirl.opt.pack.order

whether a group's accesses may move to where its vector ones are made

Source: [`src/opt/pack/order.mach`](../../../../src/opt/pack/order.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`rank`](#rank) | number the instructions of block `at` in its order, which the groups taken of it keep among those left |
| [`first_of`](#first_of) | the instruction of the group that stands first in its block of opcode `code`, NO_INSTRUCTION where it holds none |
| [`last_of`](#last_of) | the instruction of the group that stands last in its block of opcode `code`, NO_INSTRUCTION where it holds none |
| [`stalls`](#stalls) | whether a store ahead of a move's first load in its block, one of the `WINDOW` nearest, writes some of the bytes the vector load of it reads and not all of them |
| [`movable`](#movable) | whether the group's stores may move to its last store and its loads to instruction `loaded`: walking the block from the group's first access, each access of the group is open from where it stands to where it moves, and every instruction met before the last store is checked against each open one (doc/analysis/pack.md) |

---

## Functions

### rank

```mach
pub fun rank(w: *Work, at: Block)
```

number the instructions of block `at` in its order, which the groups taken of it keep among those left

| Parameter | |
| :--- | :--- |
| `w` | the visit |
| `at` | the block |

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

### stalls

```mach
pub fun stalls(w: *Work, first: Place) res[bool, mirl.pass.refusal.Error]
```

whether a store ahead of a move's first load in its block, one of the `WINDOW` nearest, writes some of the bytes the
vector load of it reads and not all of them. a processor gives a load what a store still on its way to memory writes
only where that one store holds every byte of it, so each word moved alone is given what was written to it, and the
vector load would wait

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding the move |
| `first` | the place of the first lane's load |
| **returns** | whether one does, or why the memory analysis refused |

### movable

```mach
pub fun movable(w: *Work, loaded: Instruction, last: Instruction) res[bool, mirl.pass.refusal.Error]
```

whether the group's stores may move to its last store and its loads to instruction `loaded`: walking the block from
the group's first access, each access of the group is open from where it stands to where it moves, and every
instruction met before the last store is checked against each open one (doc/analysis/pack.md)

| Parameter | |
| :--- | :--- |
| `w` | the visit, holding what the group took |
| `loaded` | where the group's loads move, one of them or the last store |
| `last` | the group's last store |
| **returns** | whether they may, or why the memory analysis refused |

