[mirl](../README.md) / [verify](README.md) / **body**

# mirl.verify.body

the rules over the shape of each body: what it names, how its blocks end, and its edges

an erased block is never walked, and an instruction is walked only where a
live block lists it, so an erased or detached instruction is skipped. the
reference rule refuses a walked instruction that names any of them or reads
a value one of them defines.

Source: [`src/verify/body.mach`](../../../src/verify/body.mach)

| Functions | |
| :--- | :--- |
| [`live`](#live) | a block the body gave out and has not erased |
| [`defined`](#defined) | a value the body gave out whose definition stands in it: a constant, a parameter its live block lists, or a result of an instruction placed in a live block, never one whose definition was removed or dropped from its block |
| [`references`](#references) | every id a walked block or instruction names is one the body holds and has not removed |
| [`terminators`](#terminators) | every live block ends in exactly one terminator, with none before it |
| [`edges`](#edges) | every edge passes one argument of each parameter's type and leads to a block other than the entry, and the entry's parameters are the signature's, or one per place once they are placed |
| [`addressing`](#addressing) | past legalisation on a target whose addressing is logical, no instruction forms or reads an address as a number, since a logical address has none, but where every pointer it reads or gives is an address the build's model holds (`addressed`), read per build since the model is the selection's |
| [`merged`](#merged) | past legalisation on a target whose addressing is logical, no path chooses a handle a descriptor binds (`mirl.target.capability.handle.bound`), and none a pointer where the build carries no variable pointer: no block but the entry takes such a handle or a pointer the build's model holds no address for (`unaddressed`), and no select chooses one, as the legalisation of merged pointers (`mirl.legal.merges`) leaves it |
| [`made`](#made) | in a module given to a schedule, no instruction is of an opcode only a pass of mirl makes, and no entry is placed, as only the abi legalisation places one |
| [`functions`](#functions-1) | code names a function's address only through func.addr, on a target whose code has them, and a call names the function it calls as its callee |
| [`assembly`](#assembly) | every immediate an inline assembly block binds is a constant |
| [`ops`](#ops) | every target op is an op of its target's catalog, binding what the op's row binds and declaring the memory the row states, and admitted by the build's selection widened by its function's own extensions |

---

## Functions

### live

```mach
pub fun live(b: *Body, k: Block) bool
```

a block the body gave out and has not erased

### defined

```mach
pub fun defined(b: *Body, v: Value) bool
```

a value the body gave out whose definition stands in it: a constant, a
parameter its live block lists, or a result of an instruction placed in a
live block, never one whose definition was removed or dropped from its block

### references

```mach
pub fun references(run: *Run) err[Error]
```

every id a walked block or instruction names is one the body holds and has not removed

### terminators

```mach
pub fun terminators(run: *Run) err[Error]
```

every live block ends in exactly one terminator, with none before it

### edges

```mach
pub fun edges(run: *Run) err[Error]
```

every edge passes one argument of each parameter's type and leads to a block
other than the entry, and the entry's parameters are the signature's, or one
per place once they are placed

### addressing

```mach
pub fun addressing(run: *Run) err[Error]
```

past legalisation on a target whose addressing is logical, no instruction
forms or reads an address as a number, since a logical address has none,
but where every pointer it reads or gives is an address the build's model
holds (`addressed`), read per build since the model is the selection's

### merged

```mach
pub fun merged(run: *Run) err[Error]
```

past legalisation on a target whose addressing is logical, no path chooses a handle a descriptor binds
(`mirl.target.capability.handle.bound`), and none a pointer where the build carries no variable pointer: no block but
the entry takes such a handle or a pointer the build's model holds no address for (`unaddressed`), and no select
chooses one, as the legalisation of merged pointers (`mirl.legal.merges`) leaves it. a condition that cannot be read
is taken as met, since the build then refused it before legalisation ended

### made

```mach
pub fun made(run: *Run) err[Error]
```

in a module given to a schedule, no instruction is of an opcode only a pass of mirl makes, and no entry is placed,
as only the abi legalisation places one

### functions

```mach
pub fun functions(run: *Run) err[Error]
```

code names a function's address only through func.addr, on a target whose
code has them, and a call names the function it calls as its callee

### assembly

```mach
pub fun assembly(run: *Run) err[Error]
```

every immediate an inline assembly block binds is a constant

### ops

```mach
pub fun ops(run: *Run) err[Error]
```

every target op is an op of its target's catalog, binding what the op's row
binds and declaring the memory the row states, and admitted by the build's
selection widened by its function's own extensions

