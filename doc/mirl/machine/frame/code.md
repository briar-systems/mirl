[mirl](../../README.md) / [machine](../README.md) / [frame](README.md) / **code**

# mirl.machine.frame.code

the frame code a target supplies

the frame decides every move of the stack and frame pointers and every
access of a slot, and a target supplies the instructions of each, as rows
of masc's catalog appended through the function's maker. this is the only
part of the frame that knows an instruction set, as the selection table is
the only part of selection that does.

a move is made through `make`, which gives the code the first scratch the
caller offers under which every instruction the move makes stands against
its row's register constraints. it makes the move under each scratch in
turn, keeps it once every instruction stands, and takes it back from the
function where one does not. a move the code states it makes naming no
scratch (`Code.scratchless`) has no scratch to choose, so it is made once as
it comes, its instructions checked only in a checked function, as the
code makes only what stands with the registers it is given.

the code states each width it loads and stores a class at as a row of data,
and the code bound to a selection admits a width only where the selection
admits its row and holds what the width itself requires, and the register's
storage through the selection takes all of it, so a load or store is never a
row the selection lacks and never moves fewer bytes than asked. every row the
code appends goes through `append`, which refuses one the selection does not
admit.

a register the frame saves by a push is pushed and popped by the row of
its width in the code's push widths, bound to the selection the same way,
and the stack pointer is released before the pops by the code's release,
the one form an unwinder that reads an epilogue by its shape takes.

an offset that scales is formed as the code states for it through
`scaled`: by instructions that step by the scale's unit themselves, or
through the register that measures the scale, which is masc's to name on
the scale's quantity. `make` refuses a move at an offset the code forms
none of before the code is asked.

Source: [`src/machine/frame/code.mach`](../../../../src/machine/frame/code.mach)

Uses types from [`mirl.ir.id`](../../ir/id.md), [`mirl.machine.class`](../class.md), [`mirl.machine.function`](../function.md).

| Type | | |
| :--- | :--- | :--- |
| [`Emit`](#emit) | `rec` | where the code appends and what it may use |
| [`Error`](#error) | `tag` | why the code wrote nothing, or frame code was not bound to a selection |
| [`Width`](#width) | `rec` | one width the code loads and stores a register of a class at |
| [`Widths`](#widths) | `rec` | widths as a pointer to static widths and a count |
| [`Steps`](#steps) | `tag` | how the code forms the part of an offset that scales |
| [`Pair`](#pair) | `def` | the instructions of a pair of registers of one width stored at, or loaded from, adjacent addresses, as aarch64's stp and ldp: the lower register at the base plus the offset and the upper one the width's bytes above it, stored when the last argument says so and loaded otherwise |
| [`Pairing`](#pairing) | `rec` | the code's pair moves |
| [`Pairs`](#pairs) | `tag` | how the code moves two registers at once |
| [`Push`](#push) | `rec` | one width the code pushes and pops a register of a class at |
| [`Pushing`](#pushing) | `rec` | how the code pushes and pops the registers a frame saves by a push |
| [`Pushes`](#pushes) | `tag` | how the code saves a register by a push |
| [`Code`](#code) | `rec` | a target's frame code, each entry appending the instructions of one move |
| [`Splits`](#splits) | `tag` | how the code adds a fixed offset one instruction does not reach |
| [`Leaves`](#leaves) | `tag` | how the code leaves a function through the routine a global holds, past its epilogue, as an arm64ec entry thunk leaves through __os_arm64x_dispatch_ret |
| [`Leave`](#leave) | `rec` | a return made through the routine a global holds |
| [`Probes`](#probes) | `tag` | how the code moves the stack pointer down by a fixed amount past pages, calling the convention's probe routine to touch each in order |
| [`Probe`](#probe) | `rec` | the stack pointer moved down by some bytes through a probe routine |
| [`Admitted`](#admitted) | `rec` | a target's frame code bound to a context |
| [`Twice`](#twice) | `rec` | a width the binding refuses, as a second one of its class and storage |
| [`Add`](#add) | `rec` | dest is src plus an offset |
| [`Mask`](#mask) | `rec` | dest is src rounded down to a multiple of a power of two |
| [`Sub`](#sub) | `rec` | dest is a minus b |
| [`Access`](#access) | `rec` | the bytes of a register stored at, or loaded from, a base register plus an offset |
| [`Paired`](#paired) | `rec` | two registers of one size moved at adjacent addresses, the lower at the base plus the offset |
| [`Stacked`](#stacked) | `rec` | a register of a size pushed below the stack pointer, or popped at it |
| [`Release`](#release) | `rec` | the stack pointer moved up by some bytes in an epilogue, before its pops |
| [`Step`](#step) | `tag` | one move of the frame code |

| Functions | |
| :--- | :--- |
| [`admit`](#admit) | bind a target's frame code to a selection |
| [`dnit`](#dnit) | give back a binding's storage |
| [`bits_of`](#bits_of) | the bits of a size in bytes, folded through a selection |
| [`pairs_at`](#pairs_at) | whether the code moves two registers at a width in one instruction |
| [`width_of`](#width_of) | the admitted width moving exactly a size into or out of a register, none when the code states none the selection admits or the register's storage does not take all of it |
| [`class_width`](#class_width) | the admitted width moving exactly a size into or out of one register of a class, as `width_of` finds for each register of it whose storage is the class's own, none when the code states none or the class's storage does not take all of it |
| [`saves_untimed`](#saves_untimed) | whether the code saves register `reg` at `size`, as the frame saves a preserved register, in constant time under the context `timed` a constant-time function's rows are asked under: the store, the pair store and the push it admits for them store the register with no timing that depends on what it holds |
| [`widest`](#widest) | the most fixed bytes, at most `room`, that the code both loads into and stores from a register at an address of a power of two alignment, 0 when none fits |
| [`push_of`](#push_of) | the push width the code pushes and pops a register at a size by, none when it states none the selection admits both rows of or the register's storage does not take all of it |
| [`append`](#append) | append one row, refused when the selection does not admit it |
| [`fewest`](#fewest) | the fewest scratches the frame code makes a move under, as the code states for it, 0 for one it makes under none or refuses under any count, as an offset it forms none of |
| [`part_of`](#part_of) | the part of a fixed offset the frame code adds first, all of it where one instruction moves the destination |
| [`bare`](#bare) | whether the frame code makes a move with no scratch register, every instruction of it standing, tried in a function of its own |
| [`make`](#make) | make one move of a target's frame code under the first scratch the emit offers that every instruction of the move stands under |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_SCRATCH` | `Slice[masc.core.register.Id]` | `Slice[rf.Id]{...}` | no scratch register |

## Types

### Emit

```mach
pub rec Emit {
    admitted:  *Admitted;
    f:         *Function;
    block:     Block;
    metadata:  Metadata;
    stack:     masc.core.register.Id;
    scratches: Slice[masc.core.register.Id];
    scratch:   opt[masc.core.register.Id];
}
```

where the code appends and what it may use

| Field | Type | |
| :--- | :--- | :--- |
| `admitted` | `*Admitted` | the frame code bound to the build's selection |
| `f` | `*Function` | the function |
| `block` | `Block` | the block it appends to |
| `metadata` | `Metadata` | the metadata of the instructions it appends, its secret mark held only by the access of a load or store (`run`) |
| `stack` | `masc.core.register.Id` | the stack pointer |
| `scratches` | `Slice[masc.core.register.Id]` | the registers it may overwrite beside its destination, in the order the caller prefers them |
| `scratch` | `opt[masc.core.register.Id]` | the one of them `make` gives the code for a move, none when there are none |

### Error

```mach
pub tag Error: u8 {
    alloc:       std.allocator.Error;
    foreign:     u32;
    twice:       Twice;
    reach:       Offset;
    scaled:      Offset;
    mask:        u64;
    access:      masc.core.register.Id;
    unadmitted:  *Row;
    made:        mirl.machine.function.Error;
    constrained: Breach;
    unpaired:    masc.core.register.Id;
    unprobed;
    unreserved: masc.core.register.Id;
    unleft;
    unpushed: masc.core.register.Id;
}
```

why the code wrote nothing, or frame code was not bound to a selection

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `foreign` | `u32` | a width naming a class of no row of the selection's file, by its place |
| `twice` | `Twice` | a second admitted load or store of one class and one storage |
| `reach` | `Offset` | an offset it cannot add or address without a scratch register, or at all |
| `scaled` | `Offset` | an offset per unit of a scale it cannot form |
| `mask` | `u64` | an alignment it cannot mask to |
| `access` | `masc.core.register.Id` | a register of a class or size it has no load or store for that the selection admits |
| `unadmitted` | `*Row` | a row the selection does not admit |
| `made` | `mirl.machine.function.Error` | the function's maker refused an instruction |
| `constrained` | `Breach` | an instruction of the move does not stand against its row's register constraints under any scratch offered, the breach under the first |
| `unpaired` | `masc.core.register.Id` | two registers the code moves in no one instruction, by the lower of them, which the frame then moves one at a time |
| `unprobed` |  | a move through a probe routine the code makes none of |
| `unreserved` | `masc.core.register.Id` | a register no emergency slot of its kind is left to save in |
| `unleft` |  | a return through a routine a global holds, which the code leaves through none of |
| `unpushed` | `masc.core.register.Id` | a register the code pushes or pops by no row the selection admits at the size asked, or the stack pointer of a release where the code pushes nothing |

### Width

```mach
pub rec Width {
    class:    *masc.core.register.Class;
    bits:     masc.core.quantity.Scaled;
    load:     *Row;
    fills:    bool;
    store:    *Row;
    offset:   bool;
    most:     u32;
    requires: masc.core.requirement.Requirement;
}
```

one width the code loads and stores a register of a class at

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `*masc.core.register.Class` | the class, by the handle masc publishes for it |
| `bits` | `masc.core.quantity.Scaled` | the bits it moves, scaled as masc states widths |
| `load` | `*Row` | the row loading them into a register |
| `fills` | `bool` | whether a load narrower than the register is known to write every remaining bit without reading it |
| `store` | `*Row` | the row storing them from a register |
| `offset` | `bool` | whether its rows take an offset beside the base register, else the base register alone holds the address |
| `most` | `u32` | the most scratches one load or store at it takes, at any offset. a width of 0 never goes through a scratch, so nothing tries one |
| `requires` | `masc.core.requirement.Requirement` | what the selection must hold beside what its rows require, none for nothing, as a width of rows another width's stand in for under an extension requires that extension missing |

### Widths

```mach
pub rec Widths {
    at:  *Width;
    len: u32;
}
```

widths as a pointer to static widths and a count

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Width` | the first width |
| `len` | `u32` | how many there are |

### Steps

```mach
pub tag Steps: u8 {
    none;
    native;
    measured;
}
```

how the code forms the part of an offset that scales

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it forms none, so a move at such an offset is refused `scaled` |
| `native` |  | by instructions that add or address a multiple of the scale's unit themselves, as sve's addvl and addpl and its mul vl addressing, and sme's addsvl under the streaming scale |
| `measured` |  | by reading the register that measures the scale's quantity into a register, then multiplying it by the bytes per unit and adding the fixed part, as rvv's vlenb |

### Pair

```mach
pub def Pair: fun(*Emit, *Width, masc.core.register.Id, masc.core.register.Id, masc.core.register.Id, Offset, bool) err[Error]
```

the instructions of a pair of registers of one width stored at, or loaded
from, adjacent addresses, as aarch64's stp and ldp: the lower register at
the base plus the offset and the upper one the width's bytes above it,
stored when the last argument says so and loaded otherwise

### Pairing

```mach
pub rec Pairing {
    code: Pair;
    row:  fun(*Width, bool) opt[*Row];
}
```

the code's pair moves

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `Pair` | the pair code, which refuses `unpaired` for a pair it has no row for |
| `row` | `fun(*Width, bool) opt[*Row]` | the row the pair code moves a pair of a width by, stored when the last argument says so and loaded otherwise, none for a width it pairs no registers of |

### Pairs

```mach
pub tag Pairs: u8 {
    none;
    code: Pairing;
}
```

how the code moves two registers at once

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it moves every register alone |
| `code` | `Pairing` | by its pair moves |

### Push

```mach
pub rec Push {
    class: *masc.core.register.Class;
    bits:  masc.core.quantity.Scaled;
    push:  *Row;
    pop:   *Row;
}
```

one width the code pushes and pops a register of a class at

| Field | Type | |
| :--- | :--- | :--- |
| `class` | `*masc.core.register.Class` | the class, by the handle masc publishes for it |
| `bits` | `masc.core.quantity.Scaled` | the bits it moves, as many as the stack pointer moves by |
| `push` | `*Row` | the row storing them just below the stack pointer and moving it down past them |
| `pop` | `*Row` | the row loading them at the stack pointer and moving it up past them |

### Pushing

```mach
pub rec Pushing {
    at:      *Push;
    len:     u32;
    stacked: fun(*Emit, *Push, masc.core.register.Id, bool) err[Error];
    release: fun(*Emit, masc.core.register.Id, Offset) err[Error];
}
```

how the code pushes and pops the registers a frame saves by a push

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `*Push` | its push widths |
| `len` | `u32` | their count |
| `stacked` | `fun(*Emit, *Push, masc.core.register.Id, bool) err[Error]` | a register pushed by its width's row, when the last argument says so, or popped |
| `release` | `fun(*Emit, masc.core.register.Id, Offset) err[Error]` | the stack pointer moved up by fixed bytes in the form an unwinder that reads an epilogue by its shape takes for the release before the pops, as windows x64's `add rsp, n` |

### Pushes

```mach
pub tag Pushes: u8 {
    none;
    rows: Pushing;
}
```

how the code saves a register by a push

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it pushes none, so a frame that pushes a save is refused `unpushed` |
| `rows` | `Pushing` | by its push widths |

### Code

```mach
pub rec Code {
    add:         fun(*Emit, masc.core.register.Id, masc.core.register.Id, Offset) err[Error];
    mask:        fun(*Emit, masc.core.register.Id, masc.core.register.Id, u64) err[Error];
    sub:         fun(*Emit, masc.core.register.Id, masc.core.register.Id, masc.core.register.Id) err[Error];
    store:       fun(*Emit, *Width, masc.core.register.Id, masc.core.register.Id, Offset) err[Error];
    load:        fun(*Emit, *Width, masc.core.register.Id, masc.core.register.Id, Offset) err[Error];
    widths:      Widths;
    scaled:      fun(Offset) Steps;
    pairs:       Pairs;
    probe:       Probes;
    pushes:      Pushes;
    adding:      u32;
    leave:       Leaves;
    split:       Splits;
    scratchless: fun(*Admitted, masc.core.register.Id, Step) bool;
    fewest:      fun(*Admitted, masc.core.register.Id, Step) u32;
}
```

a target's frame code, each entry appending the instructions of one move

| Field | Type | |
| :--- | :--- | :--- |
| `add` | `fun(*Emit, masc.core.register.Id, masc.core.register.Id, Offset) err[Error]` | dest is src plus an offset, dest the scratch it may use when it is not src |
| `mask` | `fun(*Emit, masc.core.register.Id, masc.core.register.Id, u64) err[Error]` | dest is src rounded down to a multiple of a power of two |
| `sub` | `fun(*Emit, masc.core.register.Id, masc.core.register.Id, masc.core.register.Id) err[Error]` | dest is a minus b |
| `store` | `fun(*Emit, *Width, masc.core.register.Id, masc.core.register.Id, Offset) err[Error]` | the bytes of a register stored at a base register plus an offset, by the width chosen for its class and size |
| `load` | `fun(*Emit, *Width, masc.core.register.Id, masc.core.register.Id, Offset) err[Error]` | a register loaded with the bytes at a base register plus an offset, by the width chosen for its class and size |
| `widths` | `Widths` | every width it loads and stores a class at |
| `scaled` | `fun(Offset) Steps` | how it forms an offset that scales, by its scale and bytes |
| `pairs` | `Pairs` | how it moves two registers at once, none for a set that never does |
| `probe` | `Probes` | how it moves the stack pointer down past pages through the convention's probe routine |
| `pushes` | `Pushes` | how it pushes and pops a save, none for a set that never does |
| `adding` | `u32` | the most scratches one add takes, at any offset |
| `leave` | `Leaves` | how a return leaves through the routine a global holds, in place of returning |
| `split` | `Splits` | how `add` adds a fixed offset past its one instruction's reach |
| `scratchless` | `fun(*Admitted, masc.core.register.Id, Step) bool` | whether it makes a move under a stack pointer naming no scratch whatever scratches it is offered, so it makes the same instructions, or refuses the same way, under any of them. false is always true to the code, and only costs the move a trial under each scratch |
| `fewest` | `fun(*Admitted, masc.core.register.Id, Step) u32` | the fewest scratches it makes a move under a stack pointer under, as its rows' immediates and its own choice of register decide, 0 for one it makes under none or refuses under any count |

### Splits

```mach
pub tag Splits: u8 {
    none;
    parts: fun(i64) i64;
}
```

how the code adds a fixed offset one instruction does not reach

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | in one instruction that writes the destination, the last, so a register moved in place is moved once |
| `parts` | `fun(i64) i64` | in an instruction for each part of the offset, each moving the destination, as aarch64's two immediates. it gives the part of an offset added first, the whole of one that one instruction adds, so adding each part in turn makes the instructions of the whole add |

### Leaves

```mach
pub tag Leaves: u8 {
    none;
    through: fun(*Emit, mirl.ir.id.Symbol) err[Error];
}
```

how the code leaves a function through the routine a global holds, past its
epilogue, as an arm64ec entry thunk leaves through __os_arm64x_dispatch_ret

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it leaves through none, so a frame that needs it is refused |
| `through` | `fun(*Emit, mirl.ir.id.Symbol) err[Error]` | the routine's address loaded from the global and jumped to, the return registers, the link register and the stack as they are |

### Leave

```mach
pub rec Leave {
    routine: mirl.ir.id.Symbol;
}
```

a return made through the routine a global holds

| Field | Type | |
| :--- | :--- | :--- |
| `routine` | `mirl.ir.id.Symbol` | the global's symbol in the module |

### Probes

```mach
pub tag Probes: u8 {
    none;
    called: fun(*Emit, masc.core.register.Id, u64, mirl.ir.id.Symbol) err[Error];
}
```

how the code moves the stack pointer down by a fixed amount past pages,
calling the convention's probe routine to touch each in order

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | it calls none, so a frame that needs it is refused when laid out |
| `called` | `fun(*Emit, masc.core.register.Id, u64, mirl.ir.id.Symbol) err[Error]` | the stack pointer moved down by the bytes through a call of the routine, as windows x64's `mov eax, n`, `call __chkstk` and `sub rsp, n` |

### Probe

```mach
pub rec Probe {
    stack:  masc.core.register.Id;
    bytes:  u64;
    helper: mirl.ir.id.Symbol;
}
```

the stack pointer moved down by some bytes through a probe routine

| Field | Type | |
| :--- | :--- | :--- |
| `stack` | `masc.core.register.Id` | the stack pointer |
| `bytes` | `u64` | the bytes it moves down by |
| `helper` | `mirl.ir.id.Symbol` | the routine's symbol in the module |

### Admitted

```mach
pub rec Admitted {
    code:    *Code;
    context: *masc.core.state.Context;
    loads:   Lists[Entry];
    stores:  Lists[Entry];
    most:    u32;
}
```

a target's frame code bound to a context

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `*Code` | the frame code |
| `context` | `*masc.core.state.Context` | the build's context, which admits each row |
| `loads` | `Lists[Entry]` | the widths whose load the selection admits, by the class's row in the file, each list by the bits it moves |
| `stores` | `Lists[Entry]` | the widths whose store the selection admits, the same way |
| `most` | `u32` | the most scratches one add, load or store of the code takes, the emergency slots a frame reserves at most for scavenging them |

### Twice

```mach
pub rec Twice {
    store: bool;
    at:    u32;
}
```

a width the binding refuses, as a second one of its class and storage

| Field | Type | |
| :--- | :--- | :--- |
| `store` | `bool` | whether it was refused among the stores |
| `at` | `u32` | its place in the code's widths |

### Add

```mach
pub rec Add {
    dest: masc.core.register.Id;
    src:  masc.core.register.Id;
    by:   Offset;
}
```

dest is src plus an offset

| Field | Type | |
| :--- | :--- | :--- |
| `dest` | `masc.core.register.Id` | the register written |
| `src` | `masc.core.register.Id` | the register read |
| `by` | `Offset` | the offset added |

### Mask

```mach
pub rec Mask {
    dest:  masc.core.register.Id;
    src:   masc.core.register.Id;
    align: u64;
}
```

dest is src rounded down to a multiple of a power of two

| Field | Type | |
| :--- | :--- | :--- |
| `dest` | `masc.core.register.Id` | the register written |
| `src` | `masc.core.register.Id` | the register read |
| `align` | `u64` | the power of two |

### Sub

```mach
pub rec Sub {
    dest: masc.core.register.Id;
    a:    masc.core.register.Id;
    b:    masc.core.register.Id;
}
```

dest is a minus b

| Field | Type | |
| :--- | :--- | :--- |
| `dest` | `masc.core.register.Id` | the register written |
| `a` | `masc.core.register.Id` | the register subtracted from |
| `b` | `masc.core.register.Id` | the register subtracted |

### Access

```mach
pub rec Access {
    register: masc.core.register.Id;
    base:     masc.core.register.Id;
    at:       Offset;
    size:     Offset;
}
```

the bytes of a register stored at, or loaded from, a base register plus an offset

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register stored or loaded |
| `base` | `masc.core.register.Id` | the base register |
| `at` | `Offset` | the offset from the base |
| `size` | `Offset` | how many bytes move |

### Paired

```mach
pub rec Paired {
    lower: masc.core.register.Id;
    upper: masc.core.register.Id;
    base:  masc.core.register.Id;
    at:    Offset;
    size:  Offset;
}
```

two registers of one size moved at adjacent addresses, the lower at the
base plus the offset

| Field | Type | |
| :--- | :--- | :--- |
| `lower` | `masc.core.register.Id` | the register at the lower address |
| `upper` | `masc.core.register.Id` | the register right above it |
| `base` | `masc.core.register.Id` | the base register |
| `at` | `Offset` | the lower one's offset from the base |
| `size` | `Offset` | how many bytes of each move |

### Stacked

```mach
pub rec Stacked {
    register: masc.core.register.Id;
    size:     Offset;
}
```

a register of a size pushed below the stack pointer, or popped at it

| Field | Type | |
| :--- | :--- | :--- |
| `register` | `masc.core.register.Id` | the register |
| `size` | `Offset` | how many bytes of it move |

### Release

```mach
pub rec Release {
    stack: masc.core.register.Id;
    by:    Offset;
}
```

the stack pointer moved up by some bytes in an epilogue, before its pops

| Field | Type | |
| :--- | :--- | :--- |
| `stack` | `masc.core.register.Id` | the stack pointer |
| `by` | `Offset` | the bytes it moves up by |

### Step

```mach
pub tag Step: u8 {
    add:        Add;
    mask:       Mask;
    sub:        Sub;
    store:      Access;
    load:       Access;
    store_pair: Paired;
    load_pair:  Paired;
    probe:      Probe;
    leave:      Leave;
    push:       Stacked;
    pop:        Stacked;
    release:    Release;
}
```

one move of the frame code

| Case | Payload | |
| :--- | :--- | :--- |
| `add` | `Add` | a register plus an offset |
| `mask` | `Mask` | a register rounded down |
| `sub` | `Sub` | a register minus another |
| `store` | `Access` | a register stored |
| `load` | `Access` | a register loaded |
| `store_pair` | `Paired` | two registers stored at adjacent addresses |
| `load_pair` | `Paired` | two registers loaded from adjacent addresses |
| `probe` | `Probe` | the stack pointer moved down through a routine that touches each page |
| `leave` | `Leave` | a return through the routine a global holds |
| `push` | `Stacked` | a register pushed |
| `pop` | `Stacked` | a register popped |
| `release` | `Release` | the stack released before an epilogue's pops |

## Functions

### admit

```mach
pub fun admit(a: *std.allocator.Allocator, c: *Code, ctx: *masc.core.state.Context) res[Admitted, Error]
```

bind a target's frame code to a selection

| Parameter | |
| :--- | :--- |
| `a` | the allocator the binding takes |
| `c` | the frame code |
| `ctx` | the build's context, which admits each row, and whose view fixes the bits each width moves |
| **returns** | the binding, or why it was refused |

### dnit

```mach
pub fun dnit(x: *Admitted) err[std.allocator.Error]
```

give back a binding's storage

### bits_of

```mach
pub fun bits_of(regs: *masc.core.register.Available, size: Offset) Storage
```

the bits of a size in bytes, folded through a selection

| Parameter | |
| :--- | :--- |
| `regs` | the registers of the selection, whose multipliers a scaled size folds through |
| `size` | the size |
| **returns** | its bits |

### pairs_at

```mach
pub fun pairs_at(x: *Admitted, w: *Width, store: bool) bool
```

whether the code moves two registers at a width in one instruction

| Parameter | |
| :--- | :--- |
| `x` | the code as the selection admits it |
| `w` | the width |
| `store` | whether it stores them, else loads them |
| **returns** | whether it does |

### width_of

```mach
pub fun width_of(x: *Admitted, reg: masc.core.register.Id, size: Offset, store: bool) opt[*Width]
```

the admitted width moving exactly a size into or out of a register, none
when the code states none the selection admits or the register's storage
does not take all of it

| Parameter | |
| :--- | :--- |
| `x` | the binding |
| `reg` | the register |
| `size` | the bytes moved |
| `store` | whether the width stores the register, else loads it |

### class_width

```mach
pub fun class_width(x: *Admitted, c: mirl.machine.class.Hardware, size: Offset, store: bool) opt[*Width]
```

the admitted width moving exactly a size into or out of one register of a class, as `width_of` finds for each
register of it whose storage is the class's own, none when the code states none or the class's storage does not
take all of it

| Parameter | |
| :--- | :--- |
| `x` | the binding |
| `c` | the class |
| `size` | the bytes moved |
| `store` | whether the width stores the register, else loads it |

### saves_untimed

```mach
pub fun saves_untimed(x: *Admitted, timed: *masc.core.state.Context, reg: masc.core.register.Id, size: Offset) bool
```

whether the code saves register `reg` at `size`, as the frame saves a preserved register, in constant time under
the context `timed` a constant-time function's rows are asked under: the store, the pair store and the push it
admits for them store the register with no timing that depends on what it holds. a function that holds a secret
in a preserved register that fails it would have its prologue store the caller's value and its epilogue load its
own. a register the code admits no move of at `size` passes, as the frame refuses to save it

| Parameter | |
| :--- | :--- |
| `x` | the bound frame code |
| `timed` | the context a constant-time function's rows are asked under |
| `reg` | the register |
| `size` | how many bytes of it are saved |
| **returns** | true if every save the code admits is untimed |

### widest

```mach
pub fun widest(x: *Admitted, reg: masc.core.register.Id, room: u64, align: u64) u64
```

the most fixed bytes, at most `room`, that the code both loads into and
stores from a register at an address of a power of two alignment, 0 when
none fits

| Parameter | |
| :--- | :--- |
| `x` | the binding |
| `reg` | the register |
| `room` | the bytes left to move |
| `align` | the alignment the address has |

### push_of

```mach
pub fun push_of(x: *Admitted, reg: masc.core.register.Id, size: Offset) opt[*Push]
```

the push width the code pushes and pops a register at a size by, none when
it states none the selection admits both rows of or the register's storage
does not take all of it

| Parameter | |
| :--- | :--- |
| `x` | the binding |
| `reg` | the register |
| `size` | the bytes pushed |

### append

```mach
pub fun append(e: *Emit, row: *Row, ops: Slice[Operand]) err[Error]
```

append one row, refused when the selection does not admit it

| Parameter | |
| :--- | :--- |
| `e` | where it appends |
| `row` | the row |
| `ops` | its operands |
| **returns** | ok, or why nothing was appended |

### fewest

```mach
pub fun fewest(x: *Admitted, stack: masc.core.register.Id, s: Step) u32
```

the fewest scratches the frame code makes a move under, as the code states
for it, 0 for one it makes under none or refuses under any count, as an
offset it forms none of

| Parameter | |
| :--- | :--- |
| `x` | the bound frame code |
| `stack` | the stack pointer |
| `s` | the move |

### part_of

```mach
pub fun part_of(x: *Admitted, by: i64) i64
```

the part of a fixed offset the frame code adds first, all of it where one instruction moves the destination

| Parameter | |
| :--- | :--- |
| `x` | the bound frame code |
| `by` | the offset |
| **returns** | the part, by itself where nothing is left to add |

### bare

```mach
pub fun bare(x: *Admitted, f: *Function, stack: masc.core.register.Id, s: Step) bool
```

whether the frame code makes a move with no scratch register, every
instruction of it standing, tried in a function of its own

| Parameter | |
| :--- | :--- |
| `x` | the bound frame code |
| `f` | a function whose allocator, set and checking the trial takes |
| `stack` | the stack pointer |
| `s` | the move |

### make

```mach
pub fun make(e: *Emit, s: Step) err[Error]
```

make one move of a target's frame code under the first scratch the emit
offers that every instruction of the move stands under

| Parameter | |
| :--- | :--- |
| `e` | where it appends, with the bound frame code and the scratches it is offered |
| `s` | the move |
| **returns** | ok, or why the code made nothing |

