[mirl](../../README.md) / [target](../README.md) / [capability](README.md) / **stated**

# mirl.target.capability.stated

whether a target states its declarations: `missing` names the first one of
`Capabilities` left unstated or stated inconsistently, `unlaid` the same of
its layout facts, and `conditions_within` and `data_within` refuse a
condition naming an atom the target's catalog lacks

handle kinds and op sets are held to their rules by the modules that declare
them

Source: [`src/target/capability/stated.mach`](../../../../src/target/capability/stated.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Fact`](#fact) | `tag` | a declaration a target left unstated or stated inconsistently |
| [`Judgement`](#judgement) | `def` | a test of one condition a target states, given the count of the atoms of the catalog the target is judged over, which a test of the statement alone leaves unread |

| Functions | |
| :--- | :--- |
| [`slots_stated`](#slots_stated) | whether the frame slots' space is stated and is one the target has a row for |
| [`stated_condition`](#stated_condition) | whether a condition is stated, over any catalog |
| [`conditions_within`](#conditions_within) | whether every condition the declarations state names only atoms below `atoms`, the count of the catalog of the target's instruction set and its state values, zero for a target masc serves with none |
| [`missing`](#missing) | the first declaration a target leaves unstated or states inconsistently |
| [`data_within`](#data_within) | whether every condition the layout facts state names only atoms below `atoms`, as `conditions_within` reads the declarations |
| [`unlaid`](#unlaid) | the first layout fact a target leaves unstated or states inconsistently |

---

## Types

### Fact

```mach
pub tag Fact: u8 {
    registers;
    control;
    tables;
    addressing;
    functions;
    specialization;
    values;
    evaluation;
    pointers;
    slots;
    models;
    register;
    alu;
    integers;
    vectors;
    formats;
    lowered;
    multiply;
    products;
    paired;
    shifts;
    rotate;
    and_not;
    swap;
    select;
    chained;
    truncation;
    single;
    division;
    forms;
    bulk;
    atomics;
    bytes;
    function;
    text;
    fill;
    globals;
    sections;
    alignments;
    integer_layout;
    float_layout;
    vector_rule;
    attributes;
    ops;
    handles;
    convention;
    baseline;
    addresses;
    conditions;
    long_width: u32;
    unreachable;
    displacement;
}
```

a declaration a target left unstated or stated inconsistently

### Judgement

```mach
pub def Judgement: fun(Condition, u32) bool
```

a test of one condition a target states, given the count of the atoms of the
catalog the target is judged over, which a test of the statement alone
leaves unread

## Functions

### slots_stated

```mach
pub fun slots_stated(w: *Widths) bool
```

whether the frame slots' space is stated and is one the target has a row for

### stated_condition

```mach
pub fun stated_condition(c: Condition, atoms: u32) bool
```

whether a condition is stated, over any catalog

### conditions_within

```mach
pub fun conditions_within(c: *Capabilities, atoms: u32) bool
```

whether every condition the declarations state names only atoms below
`atoms`, the count of the catalog of the target's instruction set and its
state values, zero for a target masc serves with none

### missing

```mach
pub fun missing(c: *Capabilities) opt[Fact]
```

the first declaration a target leaves unstated or states inconsistently

| Parameter | |
| :--- | :--- |
| `c` | the declarations |
| **returns** | the fact, or none when every declaration is stated |

### data_within

```mach
pub fun data_within(d: *Data, atoms: u32) bool
```

whether every condition the layout facts state names only atoms below
`atoms`, as `conditions_within` reads the declarations

### unlaid

```mach
pub fun unlaid(d: *Data) opt[Fact]
```

the first layout fact a target leaves unstated or states inconsistently

| Parameter | |
| :--- | :--- |
| `d` | the layout facts |
| **returns** | the fact, or none when every fact is stated |

