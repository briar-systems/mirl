[mirl](../../README.md) / [target](../README.md) / [capability](README.md) / **handle**

# mirl.target.capability.handle

the handle kinds a target mints: what each operand of a kind is, how a handle
of it is bound, the rules its word operands keep together, and what a target
must state of them

Source: [`src/target/capability/handle.mach`](../../../../src/target/capability/handle.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Admits`](#admits) | `tag` | what a type operand of a handle kind admits |
| [`HandlePart`](#handlepart) | `tag` | one operand of a handle kind, by its position |
| [`Holding`](#holding) | `rec` | a word operand of a handle holding one value, by its position |
| [`Binding`](#binding) | `tag` | the binding a handle of a kind is declared through: none for a value the program makes and holds in its own variables, a storage resource the shader reads and writes directly, or one it samples or fetches |
| [`Number`](#number) | `rec` | the number a texel of a handle is: a float or an integer of either signedness, of a width, and how many components the handle stores |
| [`Numbered`](#numbered) | `rec` | how a handle's texel type answers to the word operand naming the number its texels are, as an image's format does |
| [`Texels`](#texels) | `tag` | whether a kind's texel type answers to a word operand |
| [`Composed`](#composed) | `tag` | what the handle a kind composes over must hold |
| [`Composing`](#composing) | `rec` | a composing kind's typed operand, the word the handle it names holds, and the words it may not hold from a version |
| [`Apart`](#apart) | `rec` | a word a handle a kind composes over may not hold from a version on |
| [`Tie`](#tie) | `rec` | word operands a handle of a kind holds only together: where the word `when` names holds its value, each word of `then` holds its own |
| [`Attachment`](#attachment) | `tag` | whether a handle of a kind reads an attachment of the pass it runs in, and so states the index of that attachment in its binding |
| [`Confined`](#confined) | `rec` | the stages a handle of a kind exists in where a word operand holds a value, so that no entry point of another stage may reach a binding of one |
| [`Minted`](#minted) | `rec` | a handle kind a family mints |
| [`Words`](#words) | `rec` | the word operands of a handle as its kind's rules read them, the value of operand i at i and 0 where operand i is a type |
| [`Handles`](#handles) | `tag` | the handle kinds a target mints |

| Functions | |
| :--- | :--- |
| [`words_of`](#words_of) | the word operands of `h` |
| [`valued`](#valued) | whether a handle of kind `m` is a value, which a variable, a parameter and a result hold and no descriptor binds |
| [`storage`](#storage) | whether a handle of kind `m` with the word operands `words`, the value of operand i at i, is a storage resource |
| [`attachment`](#attachment-1) | whether a handle of kind `m` with the word operands `words`, the value of operand i at i, reads an attachment |
| [`confinement`](#confinement) | the rule of kind `m` that confines a handle with the word operands `words`, the value of operand i at i, to its stages, none where none does |
| [`confined_to`](#confined_to) | whether stage `model` is one of the stages `c` confines a handle to |
| [`minted`](#minted-1) | the handle kind a target mints with a name, none when it mints none |
| [`bound`](#bound) | whether a type is a handle a descriptor binds, as an image or a sampler, which a global names and a load gives |
| [`handles_stated`](#handles_stated) | whether a target's handle kinds are stated: none, or kinds each named and sorted, whose least is at most their operands and each operand stated |

---

## Types

### Admits

```mach
pub tag Admits: u8 {
    unstated;
    any;
    scalar;
    handle: str;
}
```

what a type operand of a handle kind admits

| Case | Payload | |
| :--- | :--- | :--- |
| `any` |  | any type |
| `scalar` |  | an integer or a float |
| `handle` | `str` | a handle of the kind it names |

### HandlePart

```mach
pub tag HandlePart: u8 {
    unstated;
    word:  Slice[u32];
    typed: Admits;
}
```

one operand of a handle kind, by its position

| Case | Payload | |
| :--- | :--- | :--- |
| `word` | `Slice[u32]` | a number, one of the values listed, or any where it lists none |
| `typed` | `Admits` | a type it admits |

### Holding

```mach
pub rec Holding {
    operand: u32;
    value:   u32;
}
```

a word operand of a handle holding one value, by its position

### Binding

```mach
pub tag Binding: u8 {
    unstated;
    value;
    sampled;
    storage: Holding;
}
```

the binding a handle of a kind is declared through: none for a value the
program makes and holds in its own variables, a storage resource the shader
reads and writes directly, or one it samples or fetches

| Case | Payload | |
| :--- | :--- | :--- |
| `value` |  | none, as a cooperative matrix |
| `sampled` |  | always a sampled one |
| `storage` | `Holding` | a storage one where the word operand holds the value, else a sampled one |

### Number

```mach
pub rec Number {
    float:  bool;
    signed: bool;
    bits:   u32;
    lanes:  u32;
}
```

the number a texel of a handle is: a float or an integer of either
signedness, of a width, and how many components the handle stores

### Numbered

```mach
pub rec Numbered {
    texel:  u32;
    word:   u32;
    number: fun(u32) opt[Number];
}
```

how a handle's texel type answers to the word operand naming the number its
texels are, as an image's format does

| Field | Type | |
| :--- | :--- | :--- |
| `texel` | `u32` | the typed operand that is the texel scalar |
| `word` | `u32` | the word operand |
| `number` | `fun(u32) opt[Number]` | the number a value of the word names, none for one naming any |

### Texels

```mach
pub tag Texels: u8 {
    unstated;
    none;
    numbered: Numbered;
}
```

whether a kind's texel type answers to a word operand

### Composed

```mach
pub tag Composed: u8 {
    unstated;
    none;
    holding: Composing;
}
```

what the handle a kind composes over must hold

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it composes over none, or over any handle its part admits |
| `holding` | `Composing` | its typed operand `operand` names a handle whose word operand holds the value |

### Composing

```mach
pub rec Composing {
    operand: u32;
    held:    Holding;
    apart:   Slice[Apart];
}
```

a composing kind's typed operand, the word the handle it names holds, and the words it may not hold from a version

### Apart

```mach
pub rec Apart {
    held: Holding;
    from: masc.core.requirement.Id;
    why:  str;
}
```

a word a handle a kind composes over may not hold from a version on

| Field | Type | |
| :--- | :--- | :--- |
| `held` | `Holding` | the word and the value it may not hold |
| `from` | `masc.core.requirement.Id` | the version from which it may not, as the target's catalog names it |
| `why` | `str` | the rule, which a refusal quotes |

### Tie

```mach
pub rec Tie {
    when: Holding;
    then: Slice[Holding];
    why:  str;
}
```

word operands a handle of a kind holds only together: where the word `when` names holds its value, each word of
`then` holds its own

| Field | Type | |
| :--- | :--- | :--- |
| `when` | `Holding` | the word and its value |
| `then` | `Slice[Holding]` | the words that value asks |
| `why` | `str` | the rule, which a refusal quotes |

### Attachment

```mach
pub tag Attachment: u8 {
    unstated;
    none;
    holding: Holding;
}
```

whether a handle of a kind reads an attachment of the pass it runs in, and so
states the index of that attachment in its binding

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it reads none |
| `holding` | `Holding` | it reads one where the word operand holds the value |

### Confined

```mach
pub rec Confined {
    when:   Holding;
    models: Slice[u32];
    names:  str;
    why:    str;
}
```

the stages a handle of a kind exists in where a word operand holds a value, so
that no entry point of another stage may reach a binding of one

| Field | Type | |
| :--- | :--- | :--- |
| `when` | `Holding` | the word and its value |
| `models` | `Slice[u32]` | the stages, as the family's values of them |
| `names` | `str` | the stages as the specification names them, for a refusal to quote |
| `why` | `str` | the rule, which a refusal quotes |

### Minted

```mach
pub rec Minted {
    name:       str;
    operands:   Slice[HandlePart];
    least:      u32;
    key:        str;
    binding:    Binding;
    attachment: Attachment;
    texels:     Texels;
    composed:   Composed;
    ties:       Slice[Tie];
    confined:   Slice[Confined];
}
```

a handle kind a family mints

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its family-qualified name, as `spirv.image` |
| `operands` | `Slice[HandlePart]` | what each operand is, by position |
| `least` | `u32` | how many of them a handle states, the rest optional at the end |
| `key` | `str` | the key of masc's row of the target's set the target makes the handle's type by, the operands its row's own in order, empty where the target makes it otherwise |
| `binding` | `Binding` | the binding a handle of it is declared through, or that it is a value |
| `attachment` | `Attachment` | whether a handle of it reads an attachment |
| `texels` | `Texels` | how its texel type answers to its operands |
| `composed` | `Composed` | what the handle it composes over must hold |
| `ties` | `Slice[Tie]` | the word operands it holds only together |
| `confined` | `Slice[Confined]` | the stages a handle of it exists in, by its word operands |

### Words

```mach
pub rec Words {
    at:    [16]u32;
    count: u32;
}
```

the word operands of a handle as its kind's rules read them, the value of
operand i at i and 0 where operand i is a type

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[16]u32` | the values, of the first 16 operands |
| `count` | `u32` | how many it holds |

### Handles

```mach
pub tag Handles: u8 {
    unstated;
    none;
    kinds: Slice[Minted];
}
```

the handle kinds a target mints

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it mints none, so every handle type is refused by declaration |
| `kinds` | `Slice[Minted]` | those it mints, sorted by name with no name twice |

## Functions

### words_of

```mach
pub fun words_of(h: Handle) Words
```

the word operands of `h`

### valued

```mach
pub fun valued(m: *Minted) bool
```

whether a handle of kind `m` is a value, which a variable, a parameter and a
result hold and no descriptor binds

### storage

```mach
pub fun storage(m: *Minted, words: *u32, count: u32) bool
```

whether a handle of kind `m` with the word operands `words`, the value of
operand i at i, is a storage resource

### attachment

```mach
pub fun attachment(m: *Minted, words: *u32, count: u32) bool
```

whether a handle of kind `m` with the word operands `words`, the value of
operand i at i, reads an attachment

### confinement

```mach
pub fun confinement(m: *Minted, words: *u32, count: u32) opt[*Confined]
```

the rule of kind `m` that confines a handle with the word operands `words`,
the value of operand i at i, to its stages, none where none does

### confined_to

```mach
pub fun confined_to(c: *Confined, model: u64) bool
```

whether stage `model` is one of the stages `c` confines a handle to

### minted

```mach
pub fun minted(h: Handles, name: View) opt[*Minted]
```

the handle kind a target mints with a name, none when it mints none

### bound

```mach
pub fun bound(h: Handles, t: *Table, ty: Type) bool
```

whether a type is a handle a descriptor binds, as an image or a sampler, which a global names and a load gives. a
handle that is a value (`valued`) is none

| Parameter | |
| :--- | :--- |
| `h` | the handle kinds the target mints |
| `t` | the types |
| `ty` | the type |
| **returns** | whether it is one of a kind the target mints and binds |

### handles_stated

```mach
pub fun handles_stated(h: Handles) bool
```

whether a target's handle kinds are stated: none, or kinds each named and
sorted, whose least is at most their operands and each operand stated

