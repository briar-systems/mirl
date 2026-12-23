[mirl](../../README.md) / [machine](../README.md) / [select](README.md) / **landing**

# mirl.machine.select.landing

the landings a target's table states where an indirect branch may arrive, and the properties of the code they give

a landing is a list of instructions of literal and fixed register operands (`well_formed`), as aarch64's `bti j` and
`bti c` and x86's `endbr64`. selection puts the jump landing first in every block a jump table names, and the frame
puts the entry landing ahead of the prologue of every function an indirect branch may enter. each is emitted only
where the context a function's code is made under admits every row of it, which every function's context does where
the build's does, since a function's context widens the build's and never narrows it. so where the build's context
admits both lists, every function of the object begins each place an indirect branch may arrive with its landing,
and the object states the guards that rest on them (`held`).

Source: [`src/machine/select/landing.mach`](../../../../src/machine/select/landing.mach)

Uses types from [`mirl.machine.function`](../function.md).

| Functions | |
| :--- | :--- |
| [`well_formed`](#well_formed) | whether each instruction of a landing is a row whose sources are literals and fixed registers, which name nothing of a match |
| [`admitted`](#admitted) | whether a landing states instructions and `ctx` admits every row of them |
| [`held`](#held) | whether the build of context `ctx` holds guard `g` of landing `l`: it meets the guard's requirement, and where the guard rests on the landings, it admits both the jump and the entry landing, so every function of an object made under it lands every indirect branch it may receive |
| [`put`](#put) | the landing's instruction `emit` put in block `b` of `f`, first where `front` holds and last otherwise, its operands its literals and fixed registers |

---

## Functions

### well_formed

```mach
pub fun well_formed(l: Emits) bool
```

whether each instruction of a landing is a row whose sources are literals and fixed registers, which name nothing
of a match

### admitted

```mach
pub fun admitted(ctx: *masc.core.state.Context, l: Emits) bool
```

whether a landing states instructions and `ctx` admits every row of them

### held

```mach
pub fun held(ctx: *masc.core.state.Context, l: Landing, g: *Guard) bool
```

whether the build of context `ctx` holds guard `g` of landing `l`: it meets the guard's requirement, and where the
guard rests on the landings, it admits both the jump and the entry landing, so every function of an object made
under it lands every indirect branch it may receive

### put

```mach
pub fun put(f: *mirl.machine.function.Function, b: u32, front: bool, emit: *Emit, md: Metadata) res[Instruction, mirl.machine.function.Error]
```

the landing's instruction `emit` put in block `b` of `f`, first where `front` holds and last otherwise, its operands
its literals and fixed registers

