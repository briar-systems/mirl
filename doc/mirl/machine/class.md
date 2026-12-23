[mirl](../README.md) / [machine](README.md) / **class**

# mirl.machine.class

register classes and the locations an allocator assigns

a class is a class row of masc's register file, read and never restated, or
a memory-backed class a target supplies, whose locations in memory a machine
with few registers names as registers. every api taking a class takes
either, and an allocator assigns a location of either kind.

Source: [`src/machine/class.mach`](../../../src/machine/class.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Hardware`](#hardware) | `rec` | a class row of a register file |
| [`Memory`](#memory) | `rec` | a class of memory locations a target names as registers |
| [`Class`](#class) | `tag` | a class an operand or a virtual register is of |
| [`Spill`](#spill) | `tag` | whether a value of a class may live in a frame slot between its uses |
| [`Remat`](#remat) | `tag` | how a value that is not spilled is had again where its location was taken |
| [`Policy`](#policy) | `rec` | what the allocator may do with the values of a class, the zero value letting them spill and making none again |
| [`Cell`](#cell) | `rec` | one location of a memory-backed class |
| [`Physical`](#physical) | `tag` | a location an allocator assigns |

| Functions | |
| :--- | :--- |
| [`hardware`](#hardware-1) | the class of row `index` of `file` |
| [`same`](#same) | whether two classes are the same class |
| [`valid`](#valid) | whether a class names a row its file has, or a memory-backed class |
| [`width`](#width) | the bits of each member, scaled as masc states a class row's width |
| [`count`](#count) | how many members a class's numbering spans, a hardware class's at the largest multiplier masc's quantities allow its count |
| [`addresses`](#addresses) | whether class row `index` of `file` holds values as the stack pointer `stack` does: a class of its kind, width and arity, so a register of it can take an address formed from the stack pointer and be the base of an access, as aarch64's x registers are of sp's though sp is a class of its own |
| [`alike`](#alike) | whether class row `index` of `file` holds values as register `like`'s class does: a class of its kind, width and arity, so one slot holds a register of either |
| [`holds`](#holds) | whether a location is a member of a class |
| [`of`](#of) | the class a location is a member of, reading a register's class from `file` |
| [`same_physical`](#same_physical) | whether two locations are the same location |
| [`handled`](#handled) | the hardware class of a class row of `file` given by the handle masc publishes for it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SPILLED` | `Policy` | `Policy{...}` | the policy of a class whose values spill as any other |

## Types

### Hardware

```mach
pub rec Hardware {
    file:  *masc.core.register.File;
    index: u16;
}
```

a class row of a register file

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `*masc.core.register.File` | the register file |
| `index` | `u16` | the class's row in the file |

### Memory

```mach
pub rec Memory {
    name:  str;
    width: u32;
    count: u32;
}
```

a class of memory locations a target names as registers

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | the name the target states for it, which a machine text spells it by |
| `width` | `u32` | the bits of each location |
| `count` | `u32` | how many locations it has, numbered 0 to count - 1 |

### Class

```mach
pub tag Class: u8 {
    hardware: Hardware;
    memory:   *Memory;
}
```

a class an operand or a virtual register is of

| Case | Payload | |
| :--- | :--- | :--- |
| `hardware` | `Hardware` | a class row of masc's register file |
| `memory` | `*Memory` | a memory-backed class, one static row of its target |

### Spill

```mach
pub tag Spill: u8 {
    allowed;
    never;
}
```

whether a value of a class may live in a frame slot between its uses

| Case | Payload | |
| :--- | :--- | :--- |
| `allowed` |  | it may, stored after each write and reloaded for its reads |
| `never` |  | it may not, as a flags value, which no move takes to memory |

### Remat

```mach
pub tag Remat: u8 {
    none;
    producer;
}
```

how a value that is not spilled is had again where its location was taken

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it is not made again |
| `producer` |  | the instruction that wrote it runs again, as a compare remade for the flags a branch reads |

### Policy

```mach
pub rec Policy {
    spill: Spill;
    remat: Remat;
}
```

what the allocator may do with the values of a class, the zero value
letting them spill and making none again

| Field | Type | |
| :--- | :--- | :--- |
| `spill` | `Spill` | whether they may live in a frame slot |
| `remat` | `Remat` | how one is made again |

### Cell

```mach
pub rec Cell {
    class:  *Memory;
    number: u32;
}
```

one location of a memory-backed class

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `*Memory` | the class |
| `number` | `u32` | its number within the class |

### Physical

```mach
pub tag Physical: u8 {
    register: masc.core.register.Id;
    cell:     Cell;
}
```

a location an allocator assigns

| Case | Payload | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | a register by masc's identity |
| `cell` | `Cell` | a location of a memory-backed class |

## Functions

### hardware

```mach
pub fun hardware(file: *masc.core.register.File, index: u16) Class
```

the class of row `index` of `file`

### same

```mach
pub fun same(a: Class, b: Class) bool
```

whether two classes are the same class

### valid

```mach
pub fun valid(c: Class) bool
```

whether a class names a row its file has, or a memory-backed class

### width

```mach
pub fun width(c: Class) masc.core.quantity.Scaled
```

the bits of each member, scaled as masc states a class row's width

### count

```mach
pub fun count(c: Class) u32
```

how many members a class's numbering spans, a hardware class's at the
largest multiplier masc's quantities allow its count

### addresses

```mach
pub fun addresses(file: *masc.core.register.File, stack: masc.core.register.Id, index: u16) bool
```

whether class row `index` of `file` holds values as the stack pointer `stack` does: a class of its kind, width and
arity, so a register of it can take an address formed from the stack pointer and be the base of an access, as
aarch64's x registers are of sp's though sp is a class of its own

### alike

```mach
pub fun alike(file: *masc.core.register.File, like: masc.core.register.Id, index: u16) bool
```

whether class row `index` of `file` holds values as register `like`'s class does: a class of its kind, width and
arity, so one slot holds a register of either

### holds

```mach
pub fun holds(c: Class, p: Physical) bool
```

whether a location is a member of a class

### of

```mach
pub fun of(file: *masc.core.register.File, p: Physical) opt[Class]
```

the class a location is a member of, reading a register's class from `file`

### same_physical

```mach
pub fun same_physical(a: Physical, b: Physical) bool
```

whether two locations are the same location

### handled

```mach
pub fun handled(file: *masc.core.register.File, c: *masc.core.register.Class) opt[Class]
```

the hardware class of a class row of `file` given by the handle masc publishes for it

