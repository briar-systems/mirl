[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **shuffle**

# mirl.machine.select.shuffle

a shuffle as a register target's guards read it, of a match's root or one a legalisation is about to make

each target says which shuffles it takes, by the widths its vector registers
hold. the questions about the lanes of a taken one are the same on every
target and are asked here.

Source: [`src/machine/select/shuffle.mach`](../../../../src/machine/select/shuffle.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Shuffle`](#shuffle) | `rec` | a shuffle of two vectors |
| [`Order`](#order) | `def` | whether a rule takes a shuffle, the guard on its order (`mirl.machine.select.rule.Rule.order`) |

| Functions | |
| :--- | :--- |
| [`bits_held`](#bits_held) | the bits of the wider of an operand and the result |
| [`ordered`](#ordered) | whether the lanes of the result are those of the two operands taken as one run, in order from lane `from` of it |
| [`side`](#side) | which operand lane `i` of the result comes from, 0 or 1, 0 where the two are one value |
| [`source_lane`](#source_lane) | the lane of that operand lane `i` of the result comes from |
| [`one_sided`](#one_sided) | whether every lane of the result comes from operand `which` |
| [`one_of_each`](#one_of_each) | whether the result is two lanes, the low one from operand `first` and the high one from the other, which may be the same vector |
| [`broadcast`](#broadcast) | the lane of operand `which` every lane of the result is, none for any other shuffle |

---

## Types

### Shuffle

```mach
pub rec Shuffle {
    list:    Slice[u32];
    same:    bool;
    inputs:  u32;
    outputs: u32;
    bits:    u32;
}
```

a shuffle of two vectors

| Field | Type | |
| :--- | :--- | :--- |
| `list` | `Slice[u32]` | its lane list, each lane of the result by its index in the two operands taken as one run |
| `same` | `bool` | whether its two operands are one value, whose every lane is then the first's |
| `inputs` | `u32` | the lanes of one operand |
| `outputs` | `u32` | the lanes of the result |
| `bits` | `u32` | the bits of a lane of the result |

### Order

```mach
pub def Order: fun(*Shuffle) bool
```

whether a rule takes a shuffle, the guard on its order (`mirl.machine.select.rule.Rule.order`). it reads the shuffle
alone, so what forms one asks the rules of it before any instruction holds it

## Functions

### bits_held

```mach
pub fun bits_held(s: *Shuffle) u64
```

the bits of the wider of an operand and the result

### ordered

```mach
pub fun ordered(s: *Shuffle, from: u32) bool
```

whether the lanes of the result are those of the two operands taken as one run, in order from lane `from` of it

### side

```mach
pub fun side(s: *Shuffle, i: u32) u32
```

which operand lane `i` of the result comes from, 0 or 1, 0 where the two are one value

### source_lane

```mach
pub fun source_lane(s: *Shuffle, i: u32) u32
```

the lane of that operand lane `i` of the result comes from

### one_sided

```mach
pub fun one_sided(s: *Shuffle, which: u32) bool
```

whether every lane of the result comes from operand `which`

### one_of_each

```mach
pub fun one_of_each(s: *Shuffle, first: u32) bool
```

whether the result is two lanes, the low one from operand `first` and the high one from the other, which may be the same
vector

### broadcast

```mach
pub fun broadcast(s: *Shuffle, which: u32) opt[u32]
```

the lane of operand `which` every lane of the result is, none for any other shuffle

