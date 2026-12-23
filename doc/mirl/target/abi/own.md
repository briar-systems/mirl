[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **own**

# mirl.target.abi.own

mach's own placement: how a row of mach's own convention passes and returns
values, for calls no foreign code makes or takes (`Role.mach`)

no specification states it, so mirl defines it, once for every register
machine, reading what differs per architecture from the row: its word, the
argument and result registers of each kind, the widest float its float
registers take, how many words one value may spread over, and where an
indirect result's address travels. a value is classified by words of the
row's word: a word holding only floats is a float word, one holding any
integer or pointer an integer word, and a vector a vector register holds
whole is one run of words in that register. each float of a float word
takes the next float register, so a record of two f32 travels in two, and
a vector of at most a word takes one where the float registers are vector
registers. a vector of whole runs of a vector register class the row
states (`Run`) takes a register of the class for each run instead. a value
whose words fit the spread and find registers of their kinds free travels in them, a tag's
discriminant and payload among them. a result the signature states `cases 2`
of, under a row that names a case flag (`Convention.case`), returns its
discriminant in that flag instead and its members after it from the first
byte one holds, so a caller branches on the flag (doc/machine/convention.md).
any other value travels whole on the stack as an argument and by reference
as a result. a condition and an integer narrower than 32 bits travel
extended in a register, as the signature declares. the compiler knows no
type of any library: every record, union, array and tag is placed alike.

Source: [`src/target/abi/own.mach`](../../../../src/target/abi/own.mach)

Uses types from [`mirl.target.abi.piece`](piece.md).

| Type | | |
| :--- | :--- | :--- |
| [`Word`](#word) | `tag` | what lies in one word of a value |
| [`Lying`](#lying) | `rec` | where a float word's floats lie, side by side and of one size |
| [`Words`](#words) | `rec` | the words of a value |
| [`State`](#state) | `rec` | the registers one placement draws from, and how far it has drawn |

| Functions | |
| :--- | :--- |
| [`reach`](#reach) | the most bytes a value travels in registers under row `c` or, for a row whose specification places every value, under the row of mirl's own beside it, 0 where neither states a spread |
| [`state`](#state-1) | the state of a placement under a resolved row, of its results or its arguments |
| [`words_of`](#words_of) | the words of a value, over the row's spread |
| [`address`](#address) | the piece the address of a copy travels in: the next general register, or the next stack slot |
| [`place`](#place) | place one value, as an argument or a result |
| [`results`](#results) | the result classifier of mach's own rows: one result at most, in the row's result registers or by reference |
| [`carry`](#carry) | the address of a result by reference: in the row's carrier register where it names one, and otherwise as the first argument |
| [`arguments`](#arguments) | the argument classifier of mach's own rows |
| [`tail`](#tail) | a call may be a tail call when it passes nothing on the stack and no result by reference, so it needs no area of the caller's frame past the return |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WORDS` | `usize` | `8` | the most words a value is classified over, the most any row spreads one value over |

## Types

### Word

```mach
pub tag Word: u8 {
    none;
    float: Lying;
    run:   u64;
    joined;
    integer;
}
```

what lies in one word of a value

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing |
| `float` | `Lying` | floats alone, the first at this offset in the word, of this size |
| `run` | `u64` | the first word of a vector a vector register holds whole, of this many bytes |
| `joined` |  | a later word of a run |
| `integer` |  | an integer, a pointer or anything mixed |

### Lying

```mach
pub rec Lying {
    offset: u64;
    size:   u64;
    count:  u32;
}
```

where a float word's floats lie, side by side and of one size

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `u64` | the first float's offset in the word |
| `size` | `u64` | the bytes of each |
| `count` | `u32` | how many lie in the word |

### Words

```mach
pub rec Words {
    at:     [WORDS]Word;
    words:  usize;
    memory: bool;
}
```

the words of a value

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `[WORDS]Word` | what lies in each word |
| `words` | `usize` | how many words it may lie in, the row's spread |
| `memory` | `bool` | whether it travels in memory |

### State

```mach
pub rec State {
    word:     u64;
    integers: Slice[masc.core.register.Id];
    floats:   Slice[masc.core.register.Id];
    packs:    bool;
    lanes:    u64;
    widest:   u64;
    integer:  usize;
    float:    usize;
    stack:    u64;
    spill:    bool;
    spread:   usize;
    runs:     Slice[Run];
    context:  opt[*masc.core.state.Context];
    flag:     opt[masc.core.register.Id];
}
```

the registers one placement draws from, and how far it has drawn

| Field | Type | |
| :--- | :--- | :--- |
| `word` | `u64` | the bytes of a word |
| `integers` | `Slice[masc.core.register.Id]` | the general registers in order |
| `floats` | `Slice[masc.core.register.Id]` | the float or vector registers in order |
| `packs` | `bool` | whether a float register is a vector register, holding several floats of a word and a vector of up to `lanes` bytes |
| `lanes` | `u64` | the bytes a vector register holds, 0 where they hold no vector |
| `widest` | `u64` | the bytes of the widest float a float register takes |
| `integer` | `usize` | the next general register |
| `float` | `usize` | the next float register |
| `stack` | `u64` | the next free byte of the stack area |
| `spill` | `bool` | whether anything may go on the stack, which no result may |
| `spread` | `usize` | the most words one value travels in registers |
| `runs` | `Slice[Run]` | the vector register classes a vector travels in runs of |
| `context` | `opt[*masc.core.state.Context]` | the build's selection, none where there is none |
| `flag` | `opt[masc.core.register.Id]` | the flag register a result of two cases states its case in, none for none |

## Functions

### reach

```mach
pub fun reach(c: *Convention) u64
```

the most bytes a value travels in registers under row `c` or, for a row
whose specification places every value, under the row of mirl's own beside
it, 0 where neither states a spread

### state

```mach
pub fun state(r: *Resolved, results: bool) State
```

the state of a placement under a resolved row, of its results or its
arguments

### words_of

```mach
pub fun words_of(s: *State, v: *View, at_node: u32) Words
```

the words of a value, over the row's spread

### address

```mach
pub fun address(s: *State) Piece
```

the piece the address of a copy travels in: the next general register, or
the next stack slot

### place

```mach
pub fun place(s: *State, asg: *Assignment, v: *View, value: Value, passing: *Passing) err[mirl.target.abi.piece.Error]
```

place one value, as an argument or a result

### results

```mach
pub fun results(r: *Resolved, call: *Call, asg: *Assignment) err[mirl.target.abi.piece.Error]
```

the result classifier of mach's own rows: one result at most, in the
row's result registers or by reference

### carry

```mach
pub fun carry(r: *Resolved, s: *State, asg: *Assignment)
```

the address of a result by reference: in the row's carrier register where
it names one, and otherwise as the first argument

### arguments

```mach
pub fun arguments(r: *Resolved, call: *Call, asg: *Assignment) err[mirl.target.abi.piece.Error]
```

the argument classifier of mach's own rows

### tail

```mach
pub fun tail(r: *Resolved, asg: *Assignment) bool
```

a call may be a tail call when it passes nothing on the stack and no result
by reference, so it needs no area of the caller's frame past the return

