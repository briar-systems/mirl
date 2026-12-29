[mirl](../README.md) / [target](README.md) / **vector**

# mirl.target.vector

the vector unit a build splits a fixed-length vector to

a target states its units, each under its condition (`Vectors.units`). a
vector of a lane type splits to the widest unit the build meets that packs
that lane type, so an extension a build adds that meets a wider unit, or
widens a scaled one, changes the pieces. a vector of conditions, a mask, is
packed where the unit holds masks, each lane taking the bits its masks row
states. whether an operation is packed on a unit is read from the unit's
rows (`native`). a function's code reads the split, the holding and the
rows through its basis and how it requires constant time (`split_for`,
`holds_for`, `packed`), which add the verdict the family's check left on
the basis: a function that requires constant time takes a vector of a lane
type lane by lane where the unit's loads, stores and moves of it are not
timed relative to scalars of the lane under the modes its code is read
under, and a row where no rule of it is timed relative to its lanes, and
every other function packs both. every legalisation of a function's code
asks through these, so all give one answer for one function. the vector
legalisation, mirl.legal.vector, reads the split and the rows here and
never the target's identity.

Source: [`src/target/vector.mach`](../../../src/target/vector.mach)

Uses types from [`mirl.target.basis`](basis.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why a split was not read |
| [`Piece`](#piece) | `rec` | the pieces a vector splits into |
| [`Run`](#run) | `rec` | a run of a vector's lanes |
| [`Split`](#split) | `tag` | how a build legalises a vector |
| [`Price`](#price) | `rec` | what an operation takes in instructions, as its row states them (`mirl.target.capability.Operation`) |
| [`Asked`](#asked) | `rec` | what a function's code asks of the units as it packs an operation |

| Functions | |
| :--- | :--- |
| [`meets`](#meets) | whether a build meets a unit's condition |
| [`widest`](#widest) | the bytes of the widest unit a build meets, the least width it holds a vector in, zero where the target takes every vector lane by lane or the build meets no unit of a width that bounds a vector |
| [`bits_of`](#bits_of) | the bits of one lane of a lane type, zero for a condition or a lane of no stated width |
| [`sort_of`](#sort_of) | what a class reads of a lane of a lane type |
| [`same_lane`](#same_lane) | whether two lane types are the same |
| [`split`](#split-1) | how a build splits a vector: to the widest unit it meets that packs the lane type, the one holding the most of the vector's lanes in a piece, the first stated on a tie |
| [`split_for`](#split_for) | how a function's code splits a vector: as `split` does for the function's selection, past every unit whose vectors of the lane type the function takes lane by lane |
| [`run_at`](#run_at) | the run a function's code lays a vector's lanes out in from lane `from`, an end of the run before: the piece the rest of the lanes split to (`split_for`), or the one lane, a scalar where the vector has more or no unit holds it |
| [`native`](#native) | whether a unit computes an operation over packed lanes for a build, by its rows: a row of the opcode at the lane type, giving the lane type a conversion gives, whose condition the build meets |
| [`priced`](#priced) | what an operation a function packs on a unit takes: the unit computes it for the function's selection (`native`), and the function takes neither the row nor the vectors of its lane types lane by lane, as the basis's verdict states |
| [`packed`](#packed) | whether a function packs an operation on a unit (`priced`) |
| [`holds`](#holds) | whether a unit holds a vector of a lane type and count for a build: the build meets it, it packs the lane type, its least width under the build, narrowed to the lane's reach, has room for the lanes and its counts admit them |
| [`most_held`](#most_held) | the most lanes of a lane type a unit holds in one vector for a build, as `holds` admits them, zero where it packs none |
| [`narrower_for`](#narrower_for) | the next link of the chain of units a function's code holds a lane type on, widest first: the most lanes below `lanes` that fill some such unit's register (`filled`), a power of two of at least two, so a run a vector of `lanes` leaves can go on at that count |
| [`holds_for`](#holds_for) | whether a function's code holds a vector of a lane type and count on a unit: the unit holds it for the function's selection (`holds`), and the function does not take the unit's vectors of the lane type lane by lane |
| [`halves`](#halves) | whether selection takes either half of a vector a function's code holds on a unit, in order, into a vector of half its lanes: the unit holds the vector for the function (`holds_for`) and states its halves under the build (`Unit.halves`) |
| [`halved_for`](#halved_for) | whether selection takes either half of a vector of `lanes` lanes, in order, into a vector of half its lanes, and puts two such halves together: a unit holds the vector for the function and states its halves (`halves`), and a unit holds the half |
| [`untimed`](#untimed) | whether a function of `time` on `b` finds some rule of a row of `code` at lane type `lane` that depends on a value under the modes its code is read under (`basis.Judged.untimed`), so a pass that would form the operation where the function's code held none leaves the code as it was |
| [`takes_order`](#takes_order) | whether a function of `time` on `b` takes a shuffle by a rule that depends on no value it reads: no rule of its row depends on one, or one that does not takes this order of lanes, as the rule states it (`basis.Ordered`) |
| [`timed_lanewise`](#timed_lanewise) | whether a function of `time` on `b` takes lane by lane, by the basis's verdict, the vectors of lane type `lane` some unit holds or a row of `code` at that lane type |
| [`price_regroups`](#price_regroups) | what a conversion a function's code computes packed on a unit that reads `from` lanes of `lane` and gives `count` lanes of `to` takes, as a half extension (the form `ext.low.u` and the rest) or a widening sum (`ext.sum.u`) is: the unit packs the row (`priced`), with `formed` by one no rule of serves dependent on a value (`untimed`), as a pass forming the operation asks, and the function's code holds both vectors on the unit (`holds_for`) |
| [`regroups_for`](#regroups_for) | whether a function's code computes such a conversion packed on a unit (`price_regroups`) |
| [`price_any`](#price_any) | what an operation takes on the first unit that packs it for a function and holds each vector it reads and gives at its own count, as a shuffle reads one count and gives another |
| [`packed_any`](#packed_any) | whether one unit packs an operation for a function and holds each vector it reads and gives (`price_any`) |
| [`scalar_length`](#scalar_length) | the instructions one lane of an operation takes as a scalar, as the first unit of the build that states it prices it, one where none does |
| [`packed_at`](#packed_at) | whether a unit packs an operation for a function over `lanes` lanes of both the type it reads and the one it gives, whichever unit a vector of either type splits to (`packed_any`) |
| [`price_mask`](#price_mask) | what a comparison of `lanes` lanes and the sign extension of its mask to integer lanes as wide as those compared take as the one operation a unit that widens its masks computes for a function: a row states the comparison, and the unit holds that many lanes of both types |
| [`widens_mask`](#widens_mask) | whether a unit computes a comparison and the sign extension of its mask as one operation for a function (`price_mask`) |
| [`length_staged`](#length_staged) | the instructions a function's code takes a zero or sign extension of `lanes` integers of `from` bits to `to` bits in stage by stage, as the vector legalisation then forms it: each stage doubles the lanes' width, and each piece of a stage is the extension of the piece of the stage before holding the same lanes, where the two hold as many, or the low or high half of a piece holding twice as many (the form `ext.low.u` and the rest), the stages' pieces dividing the vector whole, and at least one stage halves |
| [`staged_for`](#staged_for) | whether a function's code takes an extension stage by stage (`length_staged`) |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ONE` | `Price` | `Price{...}` | an operation of one instruction either way |

## Types

### Error

```mach
pub tag Error: u8 {
    unstated;
    condition: mirl.target.basis.Error;
    scaled;
}
```

why a split was not read

| Case | Payload | |
| :--- | :--- | :--- |
| `unstated` |  | the vectors, a unit's width or the lane type are unstated |
| `condition` | `mirl.target.basis.Error` | a unit's condition could not be read |
| `scaled` |  | a scaled unit was read with no build, or names a slot the build's selection binds no quantity to |

### Piece

```mach
pub rec Piece {
    unit:  *Unit;
    lanes: u32;
}
```

the pieces a vector splits into

| Field | Type | |
| :--- | :--- | :--- |
| `unit` | `*Unit` | the unit that holds each piece |
| `lanes` | `u32` | the lanes of each piece, lane order kept, so piece k holds lanes k times lanes onward. the last holds what is left, which splits again by its own count |

### Run

```mach
pub rec Run {
    from:   u32;
    count:  u32;
    scalar: bool;
}
```

a run of a vector's lanes

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `u32` | its first lane |
| `count` | `u32` | how many lanes it holds |
| `scalar` | `bool` | it is one lane held as a scalar of the lane type, not as a vector |

### Split

```mach
pub tag Split: u8 {
    scalar;
    pieces: Piece;
}
```

how a build legalises a vector

| Case | Payload | |
| :--- | :--- | :--- |
| `scalar` |  | one lane at a time, as no unit the build meets packs its lane type in a piece of more than none |
| `pieces` | `Piece` | in pieces a unit holds, a single one when it holds the vector whole |

### Price

```mach
pub rec Price {
    packed: u32;
    scalar: u32;
}
```

what an operation takes in instructions, as its row states them (`mirl.target.capability.Operation`)

| Field | Type | |
| :--- | :--- | :--- |
| `packed` | `u32` | over the packed lanes of one vector of the unit |
| `scalar` | `u32` | over one lane, as a scalar |

### Asked

```mach
pub rec Asked {
    basis:  opt[*Basis];
    time:   ConstantTime;
    caps:   *Capabilities;
    formed: bool;
}
```

what a function's code asks of the units as it packs an operation

| Field | Type | |
| :--- | :--- | :--- |
| `basis` | `opt[*Basis]` | the function's basis, none when the build has none |
| `time` | `ConstantTime` | how the function requires constant time |
| `caps` | `*Capabilities` | the target's declarations |
| `formed` | `bool` | a pass forms the operation, so one the code would take a value's time for is refused (`untimed`) |

## Functions

### meets

```mach
pub fun meets(ctx: opt[*masc.core.state.Context], u: *Unit) res[bool, Error]
```

whether a build meets a unit's condition

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `u` | the unit |
| **returns** | whether it does, or why its condition could not be read |

### widest

```mach
pub fun widest(ctx: opt[*masc.core.state.Context], c: *Capabilities) res[u64, Error]
```

the bytes of the widest unit a build meets, the least width it holds a
vector in, zero where the target takes every vector lane by lane or the
build meets no unit of a width that bounds a vector

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `c` | the target's declarations |
| **returns** | the bytes, or why a unit's condition or width could not be read |

### bits_of

```mach
pub fun bits_of(l: LaneType) u32
```

the bits of one lane of a lane type, zero for a condition or a lane of no
stated width

### sort_of

```mach
pub fun sort_of(l: LaneType) Sort
```

what a class reads of a lane of a lane type

### same_lane

```mach
pub fun same_lane(a: LaneType, b: LaneType) bool
```

whether two lane types are the same

### split

```mach
pub fun split(ctx: opt[*masc.core.state.Context], c: *Capabilities, lane: LaneType, lanes: u32) res[Split, Error]
```

how a build splits a vector: to the widest unit it meets that packs the
lane type, the one holding the most of the vector's lanes in a piece, the
first stated on a tie. a unit holds as many lanes as its least width under
the build, narrowed to the lane's reach, has room for, every count where it
has no width, and of those only a count it admits

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `c` | the target's declarations |
| `lane` | the vector's lane type |
| `lanes` | its lane count |
| **returns** | the split, or why it could not be read |

### split_for

```mach
pub fun split_for(b: opt[*Basis], time: ConstantTime, c: *Capabilities, lane: LaneType, lanes: u32) res[Split, Error]
```

how a function's code splits a vector: as `split` does for the function's
selection, past every unit whose vectors of the lane type the function
takes lane by lane

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `c` | the target's declarations |
| `lane` | the vector's lane type |
| `lanes` | its lane count |
| **returns** | the split, or why it could not be read |

### run_at

```mach
pub fun run_at(b: opt[*Basis], time: ConstantTime, c: *Capabilities, lane: opt[LaneType], lanes: u32, from: u32) res[Run, Error]
```

the run a function's code lays a vector's lanes out in from lane `from`, an end of the run before: the piece the rest
of the lanes split to (`split_for`), or the one lane, a scalar where the vector has more or no unit holds it

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `c` | the target's declarations |
| `lane` | the vector's lane type, none for one no unit packs |
| `lanes` | its lane count |
| `from` | the first lane of the run, below `lanes` |
| **returns** | the run, all of the lanes for a vector the code holds whole, or why the split could not be read |

### native

```mach
pub fun native(ctx: opt[*masc.core.state.Context], u: *Unit, code: Opcode, named: Form, lane: LaneType, to: LaneType) res[bool, Error]
```

whether a unit computes an operation over packed lanes for a build, by its
rows: a row of the opcode at the lane type, giving the lane type a
conversion gives, whose condition the build meets

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `u` | the unit |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type of the vector it reads |
| `to` | the lane type a conversion gives, lane for any other operation |
| **returns** | whether it does, or why the rows or a condition could not be read |

### priced

```mach
pub fun priced(b: opt[*Basis], time: ConstantTime, u: *Unit, code: Opcode, named: Form, lane: LaneType, to: LaneType) res[opt[Price], Error]
```

what an operation a function packs on a unit takes: the unit computes it for
the function's selection (`native`), and the function takes neither the
row nor the vectors of its lane types lane by lane, as the basis's verdict
states

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `u` | the unit |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type of the vector it reads |
| `to` | the lane type a conversion gives, lane for any other operation |
| **returns** | what it takes, none where the function does not pack it, or why the rows or a condition could not be read |

### packed

```mach
pub fun packed(b: opt[*Basis], time: ConstantTime, u: *Unit, code: Opcode, named: Form, lane: LaneType, to: LaneType) res[bool, Error]
```

whether a function packs an operation on a unit (`priced`)

### holds

```mach
pub fun holds(ctx: opt[*masc.core.state.Context], u: *Unit, lane: LaneType, lanes: u32) res[bool, Error]
```

whether a unit holds a vector of a lane type and count for a build: the
build meets it, it packs the lane type, its least width under the build,
narrowed to the lane's reach, has room for the lanes and its counts admit
them

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `u` | the unit |
| `lane` | the lane type |
| `lanes` | the lane count |
| **returns** | whether it does, or why its condition or width could not be read |

### most_held

```mach
pub fun most_held(ctx: opt[*masc.core.state.Context], u: *Unit, lane: LaneType) res[opt[u32], Error]
```

the most lanes of a lane type a unit holds in one vector for a build, as
`holds` admits them, zero where it packs none

| Parameter | |
| :--- | :--- |
| `ctx` | the context the build's selection opened, none when it has none |
| `u` | the unit |
| `lane` | the lane type |
| **returns** | the count, none where the unit's width bounds no count, or why its width could not be read |

### narrower_for

```mach
pub fun narrower_for(b: opt[*Basis], time: ConstantTime, c: *Capabilities, lane: LaneType, lanes: u32) res[u32, Error]
```

the next link of the chain of units a function's code holds a lane type on, widest first: the most lanes below
`lanes` that fill some such unit's register (`filled`), a power of two of at least two, so a run a vector of
`lanes` leaves can go on at that count. a target states the chain by its units alone: a wider unit, or a scaled one
stated at each multiple of its register, is one more link

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `c` | the target's declarations |
| `lane` | the lane type |
| `lanes` | the lane count the link lies below |
| **returns** | the count, zero where no unit fills a narrower register, or why a condition or a width could not be read |

### holds_for

```mach
pub fun holds_for(b: opt[*Basis], time: ConstantTime, u: *Unit, lane: LaneType, lanes: u32) res[bool, Error]
```

whether a function's code holds a vector of a lane type and count on a
unit: the unit holds it for the function's selection (`holds`), and the
function does not take the unit's vectors of the lane type lane by lane

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `u` | the unit |
| `lane` | the lane type |
| `lanes` | the lane count |
| **returns** | whether it does, or why its condition or width could not be read |

### halves

```mach
pub fun halves(b: opt[*Basis], time: ConstantTime, u: *Unit, lane: LaneType, lanes: u32) res[bool, Error]
```

whether selection takes either half of a vector a function's code holds on a unit, in order, into a vector of half
its lanes: the unit holds the vector for the function (`holds_for`) and states its halves under the build
(`Unit.halves`). whether a unit holds the half is the caller's to ask

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `u` | the unit |
| `lane` | the lane type |
| `lanes` | the lane count of the whole vector |
| **returns** | whether it does, or why a condition or width could not be read |

### halved_for

```mach
pub fun halved_for(b: opt[*Basis], time: ConstantTime, c: *Capabilities, lane: LaneType, lanes: u32) res[bool, Error]
```

whether selection takes either half of a vector of `lanes` lanes, in order, into a vector of half its lanes, and puts
two such halves together: a unit holds the vector for the function and states its halves (`halves`), and a unit holds
the half

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `c` | the target's declarations |
| `lane` | the lane type |
| `lanes` | the lane count of the whole vector |
| **returns** | whether it does, or why a condition or width could not be read |

### untimed

```mach
pub fun untimed(b: opt[*Basis], time: ConstantTime, lane: LaneType, code: Opcode, named: Form) bool
```

whether a function of `time` on `b` finds some rule of a row of `code` at
lane type `lane` that depends on a value under the modes its code is read
under (`basis.Judged.untimed`), so a pass that would form the operation where
the function's code held none leaves the code as it was

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `lane` | the lane type |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| **returns** | whether it finds one |

### takes_order

```mach
pub fun takes_order(b: opt[*Basis], time: ConstantTime, lane: LaneType, named: Form, s: *Shuffle) bool
```

whether a function of `time` on `b` takes a shuffle by a rule that depends on no value it reads: no rule of its row
depends on one, or one that does not takes this order of lanes, as the rule states it (`basis.Ordered`)

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `lane` | the lane type |
| `named` | the form the shuffle is computed as, `form.WHOLE` for the opcode itself |
| `s` | the shuffle |
| **returns** | whether it does, true of every shuffle for a function that requires no constant time |

### timed_lanewise

```mach
pub fun timed_lanewise(b: opt[*Basis], time: ConstantTime, lane: LaneType, code: Opcode, named: Form) bool
```

whether a function of `time` on `b` takes lane by lane, by the basis's
verdict, the vectors of lane type `lane` some unit holds or a row of `code`
at that lane type

### price_regroups

```mach
pub fun price_regroups(b: opt[*Basis], time: ConstantTime, u: *Unit, code: Opcode, named: Form, lane: LaneType, to: LaneType, from: u32, count: u32, formed: bool) res[opt[Price], Error]
```

what a conversion a function's code computes packed on a unit that reads `from` lanes of `lane` and gives `count`
lanes of `to` takes, as a half extension (the form `ext.low.u` and the rest) or a widening sum (`ext.sum.u`) is: the
unit packs the row (`priced`), with `formed` by one no rule of serves dependent on a value (`untimed`), as a pass
forming the operation asks, and the function's code holds both vectors on the unit (`holds_for`)

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `u` | the unit |
| `code` | the conversion |
| `named` | the form it computes the conversion as, `form.WHOLE` for the opcode itself |
| `lane` | the lane type it reads |
| `to` | the lane type it gives |
| `from` | the lanes it reads |
| `count` | the lanes it gives |
| `formed` | whether a pass forming the operation asks |
| **returns** | what it takes, none where the code does not, or why the rows, a condition or a width could not be read |

### regroups_for

```mach
pub fun regroups_for(b: opt[*Basis], time: ConstantTime, u: *Unit, code: Opcode, named: Form, lane: LaneType, to: LaneType, from: u32, count: u32, formed: bool) res[bool, Error]
```

whether a function's code computes such a conversion packed on a unit (`price_regroups`)

### price_any

```mach
pub fun price_any(a: *Asked, code: Opcode, named: Form, lane: LaneType, to: LaneType, lanes: Slice[LaneType], counts: Slice[u32]) res[opt[Price], Error]
```

what an operation takes on the first unit that packs it for a function and holds each vector it reads and gives at its
own count, as a shuffle reads one count and gives another

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `code` | the operation |
| `named` | the form it computes the operation as, `form.WHOLE` for the opcode itself |
| `lane` | the lanes it reads |
| `to` | the lanes a conversion gives, lane for any other operation |
| `lanes` | the lane type of each vector it reads and gives, a mask's condition among them |
| `counts` | the lane count of each, one for each lane type |
| **returns** | what it takes, none where no unit does, or why a unit's condition or width could not be read |

### packed_any

```mach
pub fun packed_any(a: *Asked, code: Opcode, named: Form, lane: LaneType, to: LaneType, lanes: Slice[LaneType], counts: Slice[u32]) res[bool, Error]
```

whether one unit packs an operation for a function and holds each vector it reads and gives (`price_any`)

### scalar_length

```mach
pub fun scalar_length(a: *Asked, code: Opcode, lane: LaneType, to: LaneType) res[u32, Error]
```

the instructions one lane of an operation takes as a scalar, as the first unit of the build that states it prices it,
one where none does

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `code` | the operation |
| `lane` | the type it reads |
| `to` | the type a conversion gives, lane for any other operation |

### packed_at

```mach
pub fun packed_at(a: *Asked, code: Opcode, lane: LaneType, to: LaneType, lanes: u32) res[bool, Error]
```

whether a unit packs an operation for a function over `lanes` lanes of both the type it reads and the one it gives,
whichever unit a vector of either type splits to (`packed_any`)

### price_mask

```mach
pub fun price_mask(a: *Asked, code: Opcode, lane: LaneType, lanes: u32) res[opt[Price], Error]
```

what a comparison of `lanes` lanes and the sign extension of its mask to integer lanes as wide as those compared take
as the one operation a unit that widens its masks computes for a function: a row states the comparison, and the unit
holds that many lanes of both types

| Parameter | |
| :--- | :--- |
| `a` | what the function's code asks |
| `code` | the comparison |
| `lane` | the lanes it compares |
| `lanes` | how many |
| **returns** | what they take, none where no unit does, or why a unit's condition or width could not be read |

### widens_mask

```mach
pub fun widens_mask(a: *Asked, code: Opcode, lane: LaneType, lanes: u32) res[bool, Error]
```

whether a unit computes a comparison and the sign extension of its mask as one operation for a function
(`price_mask`)

### length_staged

```mach
pub fun length_staged(b: opt[*Basis], time: ConstantTime, c: *Capabilities, code: Opcode, from: u32, to: u32, lanes: u32, formed: bool) res[opt[u32], Error]
```

the instructions a function's code takes a zero or sign extension of `lanes` integers of `from` bits to `to` bits in
stage by stage, as the vector legalisation then forms it: each stage doubles the lanes' width, and each piece of a stage is
the extension of the piece of the stage before holding the same lanes, where the two hold as many, or the low or high
half of a piece holding twice as many (the form `ext.low.u` and the rest), the stages' pieces dividing the vector whole, and
at least one stage halves. a unit packs each such operation at its counts, and with `formed` by a row as a pass
forming it asks (`price_regroups`). the extension is then made of no cut of a run from a piece wider than it

| Parameter | |
| :--- | :--- |
| `b` | the function's basis, none when the build has none |
| `time` | how the function requires constant time |
| `c` | the target's declarations |
| `code` | the extension, ext.u or ext.s |
| `from` | the bits of the lanes it reads |
| `to` | the bits of the lanes it gives, a power of two times from |
| `lanes` | its lane count |
| `formed` | whether a pass forming the extension asks |
| **returns** | how many, none where it does not, or why the split, the rows, a condition or a width could not be read |

### staged_for

```mach
pub fun staged_for(b: opt[*Basis], time: ConstantTime, c: *Capabilities, code: Opcode, from: u32, to: u32, lanes: u32, formed: bool) res[bool, Error]
```

whether a function's code takes an extension stage by stage (`length_staged`)

