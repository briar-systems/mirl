[mirl](../README.md) / [machine](README.md) / **cost**

# mirl.machine.cost

relative instruction and memory costs used under register pressure

Source: [`src/machine/cost.mach`](../../../src/machine/cost.mach)

| Functions | |
| :--- | :--- |
| [`frequency`](#frequency) | keep rare blocks distinguishable from dead uses and bound the sum over u32 events |
| [`spill`](#spill) | the cost of one use of a value spilled: a write costs its store unless the value is made again or stored all the same, and a read its load, or a move where the value is made again |
| [`save`](#save) | the cost of the frame saving a preserved register at its entry, `entry` the entry's frequency, and restoring it at its returns, which run as often together |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOVE` | `u64` | `1` |  |
| `MEMORY` | `u64` | `2` |  |
| `STORED` | `u8` | `0` | a value spilled is stored after each write and loaded at its reads |
| `REMADE` | `u8` | `1` | a value spilled is made again at its reads, from its frame address or its constant, and never stored |
| `HOMED` | `u8` | `2` | a value spilled is loaded at its reads from the slot a store of the input already puts it in, and never stored |
| `KEPT` | `u8` | `3` | a piece of a value at home all the same, loaded at its reads once spilled |

## Functions

### frequency

```mach
pub fun frequency(s: *Shape, block: u32) u64
```

keep rare blocks distinguishable from dead uses and bound the sum over u32 events

### spill

```mach
pub fun spill(weight: u64, write: bool, held: u8) u64
```

the cost of one use of a value spilled: a write costs its store unless the value is made again or stored
all the same, and a read its load, or a move where the value is made again

### save

```mach
pub fun save(entry: u64) u64
```

the cost of the frame saving a preserved register at its entry, `entry` the entry's frequency, and restoring it at
its returns, which run as often together

