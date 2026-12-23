[mirl](../../README.md) / [target](../README.md) / [register](README.md) / **machine**

# mirl.target.register.machine

the build of a register machine: masc's instruction set for its
architecture, the target's baseline extensions and the ones a build adds
selected from it once, the registers that selection gives and every calling
convention row of the target resolved through them

the registers are the basis's view, which its context reads, and the
convention resolved through the context points at it, so the build stays
put until `dnit`. the build holds the one format registry of mink a
compile lends its object writer and round trip. a target that states no convention row is
refused before anything is selected.

Source: [`src/target/register/machine.mach`](../../../../src/target/register/machine.mach)

| Functions | |
| :--- | :--- |
| [`init`](#init) | open a register machine's build in place |
| [`dnit`](#dnit) | give back what `init` made |

---

## Functions

### init

```mach
pub fun init(b: *Build, a: *std.allocator.Allocator, t: *Target, added: Slice[str]) err[Error]
```

open a register machine's build in place

| Parameter | |
| :--- | :--- |
| `b` | where it is made, and stays until `dnit` |
| `a` | the allocator its storage comes from |
| `t` | the target |
| `added` | extension names to add to the baseline, as the instruction set names them |
| **returns** | ok, or why it was not made, leaving nothing to close: the target states no convention rows or one with no register file, its selection or context was refused or a row did not resolve through the context |

### dnit

```mach
pub fun dnit(b: *Build)
```

give back what `init` made

