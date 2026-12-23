[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **arguments**

# mirl.pass.analysis.arguments

inferred argument effects for direct calls before ABI placement

Source: [`src/pass/analysis/arguments.mach`](../../../../src/pass/analysis/arguments.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Footprint`](#footprint) | `rec` | each low bit names an entry parameter |

| Functions | |
| :--- | :--- |
| [`bit`](#bit) | parameter mask for a zero based argument position |
| [`root`](#root) | trace only operations that preserve the root |
| [`observe`](#observe) | record where a pointer leaves the set of tracked address operations |
| [`include`](#include) | translate the callee's parameter positions into the caller's |
| [`lookup`](#lookup) | a summary is local to one pipeline and one unplaced body revision |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OTHER` | `u64` | `1u64 << 63` | an access whose root is outside the represented parameters |
| `ALL` | `u64` | `0xffffffffffffffff` | every represented parameter and any other address |

## Types

### Footprint

```mach
pub rec Footprint {
    stamp:   u64;
    reads:   u64;
    writes:  u64;
    escapes: u64;
    returns: u64;
}
```

each low bit names an entry parameter

| Field | Type | |
| :--- | :--- | :--- |
| `stamp` | `u64` | body revision used to infer these facts |
| `reads` | `u64` | roots read through |
| `writes` | `u64` | roots written through |
| `escapes` | `u64` | parameters that may reach storage outside the call: given to an operation no rule follows, as a value stored or passed to a callee the unit does not follow, which keeps what it is given, and nothing that only compares it |
| `returns` | `u64` | parameters that may contribute to the result |

## Functions

### bit

```mach
pub fun bit(index: usize) u64
```

parameter mask for a zero based argument position

### root

```mach
pub fun root(b: *Body, v: Value) u64
```

trace only operations that preserve the root

### observe

```mach
pub fun observe(b: *Body, d: *InstructionData, r: *Row, out: *Footprint)
```

record where a pointer leaves the set of tracked address operations

### include

```mach
pub fun include(b: *Body, call: *InstructionData, callee: Footprint, out: *Footprint) bool
```

translate the callee's parameter positions into the caller's

### lookup

```mach
pub fun lookup(m: *Module, facts: *Vector[Footprint], f: Function, call: *InstructionData) opt[Footprint]
```

a summary is local to one pipeline and one unplaced body revision

