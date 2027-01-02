[mirl](../README.md) / [target](README.md) / **remark**

# mirl.target.remark

missed loop optimizations and why, retained only while the instructions they are about remain in a loop, and the
optimizations a function asks for that were made

a remark is one record whatever pass gives it: the optimization it missed, the instruction it is about, and its
cause, which is one of three. a fact is missing: the optimization needed something true of a pointer or a value that
no promise or proof gave, and the remark names the fact, what it is about and the instruction that stands against
it. no pass handles the shape: the loop or instruction is not one any form the pass knows fits, named in static text.
the cost model declined: the pass weighed the forms it could make and kept the scalar one, and the remark carries
both costs. a front end renders all three in one place, from the record alone

an optimization made is a record of its own (`Applied`), which no requirement reads and nothing withdraws

Source: [`src/target/remark.mach`](../../../src/target/remark.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Missed`](#missed) | `tag` | the optimization a remark says was missed |
| [`Need`](#need) | `tag` | a fact an optimization needed |
| [`Missing`](#missing) | `rec` | a missing fact and its evidence |
| [`Stop`](#stop) | `rec` | the instruction that stops an optimization, by what a front end shows of it, as a later pass may rewrite or remove it |
| [`Shape`](#shape) | `rec` | a shape no form of the pass fits |
| [`Cost`](#cost) | `rec` | what the cost model compared, in estimated instructions: over every trip of a loop of known trips, and otherwise over one trip of the vector form |
| [`Cause`](#cause) | `tag` | why an optimization was missed |
| [`Subject`](#subject) | `rec` | the instruction a remark is about |
| [`Remark`](#remark) | `rec` | one remark a compilation gave |
| [`Made`](#made) | `tag` | an optimization that was made |
| [`Applied`](#applied) | `rec` | what a compilation says of one optimization it made, as `Remark` does of one it missed |

| Functions | |
| :--- | :--- |
| [`same_missed`](#same_missed) | whether two remarks miss the same optimization |
| [`subject_of`](#subject_of) | instruction `i` of function `f` of body `b`, as the subject of a remark |
| [`of`](#of) | the remark that optimization `missed` was missed at instruction `i` of function `f` of body `b`, for `cause` |
| [`whole`](#whole) | the cause that no form of a pass fits a shape as a whole |
| [`stopped`](#stopped) | the cause that no form of a pass fits a shape for one instruction of it |
| [`calling`](#calling) | the cause that no form of a pass fits a shape for one call of it |
| [`kept`](#kept) | the remark that `store` keeps `load` in their loop, both of function `f` of body `b`: the load stays only because the store may write the bytes it reads |
| [`root`](#root) | the position among the function's parameters of the one address `v` is computed from by address arithmetic alone, none where it is computed otherwise |
| [`against`](#against) | the instruction that stands against a remark's missing fact, none for a remark of another cause or one nothing stands against |
| [`same_subject`](#same_subject) | give only the latest decision for each optimization at an instruction |
| [`same_position`](#same_position) | whether two decisions share a source position and optimization |
| [`preferred`](#preferred) | whether `x` is shown before `y` of the same optimization and source position, as a loop's copies made by versioning or inlining share one: the original site's before a copy's, and then a missing fact, which a promise may give, before a cost, before a shape |

---

## Types

### Missed

```mach
pub tag Missed: u8 {
    hoist;
    vectorise;
    divide;
    nest;
}
```

the optimization a remark says was missed

| Case | Payload | |
| :--- | :--- | :--- |
| `hoist` |  | a load runs on every trip of its loop: loop invariant code motion (`mirl.opt.licm`) did not move it before the loop, and carrying (`mirl.opt.carry`) did not read its place as a value carried around it |
| `vectorise` |  | a loop stays scalar (`mirl.opt.vectorise`). its remark is about the loop's header branch |
| `divide` |  | an unsigned division or remainder by a value the same on every trip of its loop stays a division where a shift or a mask would do (`mirl.opt.reduce`) |
| `nest` |  | the outer trips of a loop around another run in no lanes, though its function lets them (`mirl.ir.function.FunctionData.uneven`, `mirl.opt.vectorise.nest`). its remark is about the outer loop's header branch, and one that the inner loop stays scalar is about that loop's own trips alone |

### Need

```mach
pub tag Need: u8 {
    apart;
    power;
    regroup;
}
```

a fact an optimization needed

| Case | Payload | |
| :--- | :--- | :--- |
| `apart` |  | no store through another pointer writes the bytes an access reads through its pointer, as a parameter's `apart` promise states (`mirl.ir.function.Fact.apart`) |
| `power` |  | a value is a power of two |
| `regroup` |  | a float sum or product carried around a loop may be computed in another grouping, as the build's float reassociation permits (`mirl.ir.relaxation.FLOAT_REASSOC`) |

### Missing

```mach
pub rec Missing {
    need:    Need;
    access:  Instruction;
    root:    opt[u32];
    of:      Value;
    against: opt[Instruction];
    at:      opt[Location];
}
```

a missing fact and its evidence

| Field | Type | |
| :--- | :--- | :--- |
| `need` | `Need` | which fact |
| `access` | `Instruction` | the instruction the fact is needed for: the load whose bytes must lie apart, the division whose divisor must be a power of two, the float operation that must regroup |
| `root` | `opt[u32]` | the position among the function's parameters of the one the fact is about: for `apart`, the pointer the access's address is computed from by address arithmetic alone (`root`), none where it is computed otherwise or the instruction against it addresses through the same one, so no promise of a parameter gives the fact; for `power`, the divisor where it is a parameter of the function's entry; none for `regroup` |
| `of` | `Value` | the value the fact is about: the access's address for `apart`, the divisor for `power`, the value carried around the loop for `regroup` |
| `against` | `opt[Instruction]` | the instruction that stands against the fact, as the store that may write the bytes the access reads, none where nothing in the code contradicts it and it is only unproved |
| `at` | `opt[Location]` | the location of `against`, none where it is none or the module was lowered without locations |

### Stop

```mach
pub rec Stop {
    code:   Opcode;
    at:     opt[Location];
    callee: opt[Function];
}
```

the instruction that stops an optimization, by what a front end shows of it, as a later pass may rewrite or remove it

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `Opcode` | its opcode |
| `at` | `opt[Location]` | the source location it was built for, or none |
| `callee` | `opt[Function]` | the function it calls, none where it calls none or one no operand names |

### Shape

```mach
pub rec Shape {
    what: str;
    by:   opt[Stop];
}
```

a shape no form of the pass fits

| Field | Type | |
| :--- | :--- | :--- |
| `what` | `str` | the reason, in static text a front end shows as it is: "the loop ..." for a loop's, "the outer loop ..." and the like for a nest's |
| `by` | `opt[Stop]` | the operation, load or store the reason is about, none where it is about the loop as a whole |

### Cost

```mach
pub rec Cost {
    scalar: u64;
    vector: u64;
}
```

what the cost model compared, in estimated instructions: over every trip of a loop of known trips, and otherwise over
one trip of the vector form

| Field | Type | |
| :--- | :--- | :--- |
| `scalar` | `u64` | the trips of the loop as it is |
| `vector` | `u64` | the cheapest vector form of them, its checks and tail included where the trips are known |

### Cause

```mach
pub tag Cause: u8 {
    fact:  Missing;
    shape: Shape;
    cost:  Cost;
}
```

why an optimization was missed

| Case | Payload | |
| :--- | :--- | :--- |
| `fact` | `Missing` | a fact is missing |
| `shape` | `Shape` | no pass handles the shape |
| `cost` | `Cost` | the cost model declined |

### Subject

```mach
pub rec Subject {
    function:    Function;
    instruction: Instruction;
    location:    opt[Location];
    scope:       opt[Scope];
}
```

the instruction a remark is about

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | its function |
| `instruction` | `Instruction` | the instruction |
| `location` | `opt[Location]` | the source location it was built for, or none |
| `scope` | `opt[Scope]` | the innermost debug scope it stands in, or none for its function's own body |

### Remark

```mach
pub rec Remark {
    missed:  Missed;
    subject: Subject;
    cause:   Cause;
}
```

one remark a compilation gave

| Field | Type | |
| :--- | :--- | :--- |
| `missed` | `Missed` | the optimization |
| `subject` | `Subject` | the instruction it is about |
| `cause` | `Cause` | why it was missed |

### Made

```mach
pub tag Made: u8 {
    nest: u32;
}
```

an optimization that was made

| Case | Payload | |
| :--- | :--- | :--- |
| `nest` | `u32` | the outer trips of a loop around another run in lanes, this many at once in the widest of its vector forms (`mirl.opt.vectorise.nest`). it is about the outer loop's header branch |

### Applied

```mach
pub rec Applied {
    made:    Made;
    subject: Subject;
}
```

what a compilation says of one optimization it made, as `Remark` does of one it missed

| Field | Type | |
| :--- | :--- | :--- |
| `made` | `Made` | the optimization, and how far it went |
| `subject` | `Subject` | the instruction it is about, as it stood before |

## Functions

### same_missed

```mach
pub fun same_missed(a: Missed, b: Missed) bool
```

whether two remarks miss the same optimization

### subject_of

```mach
pub fun subject_of(f: Function, b: *Body, i: Instruction) Subject
```

instruction `i` of function `f` of body `b`, as the subject of a remark

### of

```mach
pub fun of(missed: Missed, f: Function, b: *Body, i: Instruction, cause: Cause) Remark
```

the remark that optimization `missed` was missed at instruction `i` of function `f` of body `b`, for `cause`

### whole

```mach
pub fun whole(what: str) Cause
```

the cause that no form of a pass fits a shape as a whole

| Parameter | |
| :--- | :--- |
| `what` | the reason, in static text |
| **returns** | the cause |

### stopped

```mach
pub fun stopped(what: str, b: *Body, i: Instruction) Cause
```

the cause that no form of a pass fits a shape for one instruction of it

| Parameter | |
| :--- | :--- |
| `what` | the reason, in static text |
| `b` | the body the instruction is of |
| `i` | the instruction |
| **returns** | the cause |

### calling

```mach
pub fun calling(what: str, b: *Body, i: Instruction, callee: opt[Function]) Cause
```

the cause that no form of a pass fits a shape for one call of it

| Parameter | |
| :--- | :--- |
| `what` | the reason, in static text |
| `b` | the body the call is of |
| `i` | the call |
| `callee` | the function it calls, none where no operand names one |
| **returns** | the cause |

### kept

```mach
pub fun kept(f: Function, b: *Body, load: Instruction, store: Instruction) Remark
```

the remark that `store` keeps `load` in their loop, both of function `f` of body `b`: the load stays only because the
store may write the bytes it reads

### root

```mach
pub fun root(b: *Body, v: Value) opt[u32]
```

the position among the function's parameters of the one address `v` is computed from by address arithmetic alone,
none where it is computed otherwise

### against

```mach
pub fun against(r: Remark) opt[Instruction]
```

the instruction that stands against a remark's missing fact, none for a remark of another cause or one nothing
stands against

### same_subject

```mach
pub fun same_subject(x: Remark, y: Remark) bool
```

give only the latest decision for each optimization at an instruction

### same_position

```mach
pub fun same_position(x: Remark, y: Remark) bool
```

whether two decisions share a source position and optimization

### preferred

```mach
pub fun preferred(t: *Table, x: Remark, y: Remark) bool
```

whether `x` is shown before `y` of the same optimization and source position, as a loop's copies made by versioning
or inlining share one: the original site's before a copy's, and then a missing fact, which a promise may give, before
a cost, before a shape. `t` is the debug table of their module

