[mirl](../README.md) / [machine](README.md) / **cost**

# mirl.machine.cost

relative instruction and memory costs used under register pressure

the measure is the selection tables' own, two for each instruction (`mirl.machine.select.rule.Rule.cost`), so what a
table states of an instruction that makes a constant is weighed as it stands against a move and an access of memory

Source: [`src/machine/cost.mach`](../../../src/machine/cost.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Prices`](#prices) | `rec` | what a target states each instruction costs that makes a constant alone |

| Functions | |
| :--- | :--- |
| [`prices`](#prices-1) | the prices the constant rules of a selection table state |
| [`prices_dnit`](#prices_dnit) | give back what `prices` made |
| [`making`](#making) | the cost of making a constant once by the instruction of row `r` alone: an access of memory where it loads the constant, else what the target states of the row, or a move where it states nothing |
| [`frequency`](#frequency) | keep rare blocks distinguishable from dead uses and bound the sum over u32 events |
| [`spill`](#spill) | the cost of one use of a value spilled: a write costs its store unless the value is made again or stored all the same, and a read its load, or making it where the value is made again |
| [`save`](#save) | the cost of the frame saving a preserved register at its entry, `entry` the entry's frequency, and restoring it at its returns, which run as often together |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOVE` | `u64` | `2` |  |
| `MEMORY` | `u64` | `4` |  |
| `STORED` | `u8` | `0` | a value spilled is stored after each write and loaded at its reads |
| `REMADE` | `u8` | `1` | a value spilled is made again at its reads, from its frame address or its constant, and never stored |
| `HOMED` | `u8` | `2` | a value spilled is loaded at its reads from the slot a store of the input already puts it in, and never stored |
| `KEPT` | `u8` | `3` | a piece of a value at home all the same, loaded at its reads once spilled |

## Types

### Prices

```mach
pub rec Prices {
    rows: std.collections.map.Map[usize, u32];
}
```

what a target states each instruction costs that makes a constant alone

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `std.collections.map.Map[usize, u32]` | by the address of the instruction's row, the cost of the constant rule whose expansion is that instruction |

## Functions

### prices

```mach
pub fun prices(a: *std.allocator.Allocator, constants: Rules) res[Prices, std.allocator.Error]
```

the prices the constant rules of a selection table state. a rule of several instructions prices none of them, and the
least stands where rules of one row state more than one

### prices_dnit

```mach
pub fun prices_dnit(p: *Prices) err[std.allocator.Error]
```

give back what `prices` made

### making

```mach
pub fun making(p: *Prices, r: *Row) u64
```

the cost of making a constant once by the instruction of row `r` alone: an access of memory where it loads the
constant, else what the target states of the row, or a move where it states nothing

### frequency

```mach
pub fun frequency(s: *Shape, block: u32) u64
```

keep rare blocks distinguishable from dead uses and bound the sum over u32 events

### spill

```mach
pub fun spill(weight: u64, write: bool, held: u8, made: u64) u64
```

the cost of one use of a value spilled: a write costs its store unless the value is made again or stored
all the same, and a read its load, or making it where the value is made again

| Parameter | |
| :--- | :--- |
| `weight` | how often the use runs |
| `write` | whether it is a write |
| `held` | how the value is held |
| `made` | what making it once costs, read only for one made again |
| **returns** | the cost |

### save

```mach
pub fun save(entry: u64) u64
```

the cost of the frame saving a preserved register at its entry, `entry` the entry's frequency, and restoring it at
its returns, which run as often together

