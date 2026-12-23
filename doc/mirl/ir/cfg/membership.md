[mirl](../../README.md) / [ir](../README.md) / [cfg](README.md) / **membership**

# mirl.ir.cfg.membership

where a body's values and their uses stand against its loops

the loops (`mirl.ir.cfg.loops`) are found over blocks alone. a pass that moves or copies one asks of values: whether
the loop defines one, so it may differ from one trip to the next, and whether anything past the loop reads what it
defines, so the loop's trips may be put in another order. both are read from the block a value or a use stands in.
an instruction taken out of its block stands in none, and no loop holds it.

cost: a block or a home is one lookup, a use list its length, and `kept_inside` every instruction of the loop with
the uses of its results.

Source: [`src/ir/cfg/membership.mach`](../../../../src/ir/cfg/membership.mach)

| Functions | |
| :--- | :--- |
| [`block_of`](#block_of) | the block an instruction stands in, NONE for one that stands in none |
| [`holds`](#holds) | whether an instruction stands in a block of a loop |
| [`home`](#home) | the block a value is defined in, NONE for a constant and for the result of an instruction that stands in no block |
| [`defines`](#defines) | whether a loop defines a value, so it may differ from one trip to the next |
| [`used_inside`](#used_inside) | whether every use of a value stands in a loop |
| [`kept_inside`](#kept_inside) | whether nothing outside a loop reads a value the loop defines |

---

## Functions

### block_of

```mach
pub fun block_of(b: *Body, i: Instruction) Block
```

the block an instruction stands in, NONE for one that stands in none

### holds

```mach
pub fun holds(b: *Body, l: *Loops, n: u32, i: Instruction) bool
```

whether an instruction stands in a block of a loop

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `l` | its loops |
| `n` | the loop |
| `i` | the instruction |
| **returns** | whether it does, false for one that stands in no block |

### home

```mach
pub fun home(b: *Body, v: Value) Block
```

the block a value is defined in, NONE for a constant and for the result of an instruction that stands in no block

### defines

```mach
pub fun defines(b: *Body, l: *Loops, n: u32, v: Value) bool
```

whether a loop defines a value, so it may differ from one trip to the next

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `l` | its loops |
| `n` | the loop |
| `v` | the value |
| **returns** | whether a block of the loop has it as a parameter or holds the instruction that gives it |

### used_inside

```mach
pub fun used_inside(b: *Body, l: *Loops, n: u32, v: Value) bool
```

whether every use of a value stands in a loop

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `l` | its loops |
| `n` | the loop |
| `v` | the value |
| **returns** | whether no instruction outside the loop reads it, true for a value nothing reads |

### kept_inside

```mach
pub fun kept_inside(b: *Body, l: *Loops, n: u32, most: opt[usize]) bool
```

whether nothing outside a loop reads a value the loop defines

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `l` | its loops |
| `n` | the loop |
| `most` | the most instructions the loop may hold for the answer to be worth its walk, a loop of more answered false where the walk passes the bound, none for no bound |
| **returns** | whether every use of every value it defines stands in it |

