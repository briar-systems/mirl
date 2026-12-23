[mirl](../README.md) / [machine](README.md) / **timing**

# mirl.machine.timing

the machine form's constant-time check of a selected function

selection leaves every value in a virtual register, and a virtual register
holds a secret when the function states it may, as the ir value it was
made for is secret. for an instruction of a row, a secret
in an operand the row reads is asked of the row's class under the context
the function runs under (`mirl.ct.latency`), and a secret in a register an
address is formed from is a memory access whose address is formed from a
secret. the walk of the encoded bytes decides the rest, as the copies,
frame and loops the later steps make, so a target's loops and the
target-neutral pseudo-instructions are not asked here. a refusal is masc's
one record, at the instruction and the operand that holds the secret. a
conditional branch selection marked as declassifying reads what it tests as
public, as the walk's declassify point there says, and any other
declassifying instruction leaves what it writes public.

the timing of the integer multiply at a width (`multiply`) is read the same
way, off the rows of every rule of the build's selection table that covers
each multiply the legalisations make of it (`realized`), so a front end asks
mirl, as mach's `$mach.build.ct_mul` does, and never states it.

Source: [`src/machine/timing.mach`](../../../src/machine/timing.mach)

Uses types from [`mirl.ct`](../ct.md), [`mirl.ir.id`](../ir/id.md), [`mirl.ir.type.table`](../ir/type/table.md), [`mirl.target.basis`](../target/basis.md).

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `rec` | a secret where constant-time code may hold none |
| [`Multiply`](#multiply) | `tag` | whether an integer multiply of a width runs in time independent of its operands on a build |

| Functions | |
| :--- | :--- |
| [`check`](#check) | the machine form's constant-time check of a selected function |
| [`mark_slots`](#mark_slots) | the slots of the allocated function `allocated` that may hold a secret marked so: a frame local of the selected function `selected` that an instruction writing a secret stores into, and a spill slot the allocator gave a value that may hold a secret, as the spill that writes it is secret |
| [`multiply`](#multiply-1) | whether the integer multiply `op` of `width` bits runs in time independent of its operands on build `b`, as the legalisations make it |
| [`multiply_guaranteed`](#multiply_guaranteed) | whether the integer multiply `op` of `width` bits on build `b` runs in time independent of its operands under the timing modes the build guarantees (`mirl.ct.guaranteed`), as a hard constant-time function holds it |
| [`shifts`](#shifts) | whether some expansion of rule `r` that `from` admits has a row with an operand whose role under `from` is not its role under `to`, as an aarch64 fabs's destination is read under nep=on and not under nep=off |
| [`admitted`](#admitted) | whether rule `r` is admitted under `ctx`, so selection may choose it |
| [`may_select`](#may_select) | whether rule `r` may select instruction `i` of body `b`: its root is of the instruction's opcode and each type test of the root's operands and results holds of the instruction's types, an operand of the first two read either way round as a commuting root matches them |

---

## Types

### Error

```mach
pub rec Error {
    instruction: u32;
    refusal:     masc.core.ct.Refusal;
}
```

a secret where constant-time code may hold none

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `u32` | the instruction, by its index in the function |
| `refusal` | `masc.core.ct.Refusal` | masc's record |

### Multiply

```mach
pub tag Multiply: u8 {
    constant;
    under: mirl.ct.Needs;
    variable;
    helper;
    unclassified;
}
```

whether an integer multiply of a width runs in time independent of its operands on a build

| Case | Payload | |
| :--- | :--- | :--- |
| `constant` |  | it does under the timing modes the system sets for every process |
| `under` | `mirl.ct.Needs` | it does only under these timing modes too (`mirl.ct.Needs`), each named by the feature that guarantees it (`mirl.ct.missing`), as dit on aarch64 and zkt on riscv |
| `variable` |  | it does under no timing mode the set has |
| `helper` |  | a helper computes it, or no rule of the build's selection table covers a multiply it is made of |
| `unclassified` |  | the build's instruction set classifies no instruction's timing, or guarantees none, or mirl carries no selection table for it |

## Functions

### check

```mach
pub fun check(a: *std.allocator.Allocator, f: *Function, ctx: *masc.core.state.Context) res[opt[Error], std.allocator.Error]
```

the machine form's constant-time check of a selected function

| Parameter | |
| :--- | :--- |
| `a` | the allocator the check's storage comes from, given back before it returns |
| `f` | the function |
| `ctx` | the context it runs under |
| **returns** | the first secret it holds where it may hold none, none when it holds none, or why there was no storage |

### mark_slots

```mach
pub fun mark_slots(selected: *Function, allocated: *Function)
```

the slots of the allocated function `allocated` that may hold a secret marked so: a frame local of the selected
function `selected` that an instruction writing a secret stores into, and a spill slot the allocator gave a value
that may hold a secret, as the spill that writes it is secret. allocation keeps the selected function's slots
first, in order

### multiply

```mach
pub fun multiply(a: *std.allocator.Allocator, isas: *Isas, b: *Build, op: Opcode, width: u32) res[Multiply, mirl.target.basis.Error]
```

whether the integer multiply `op` of `width` bits runs in time independent of its operands on build `b`, as the
legalisations make it

| Parameter | |
| :--- | :--- |
| `a` | the allocator a context with a timing mode's extension takes |
| `isas` | the instruction sets mirl carries for the build's family |
| `b` | the build, opened for its target |
| `op` | the multiply, `mul` for the low half or one of `mul.high.u`, `mul.high.s` and `mul.high.su` |
| `width` | the width of its operands, in bits |
| **returns** | how its time depends on its operands, or why there was no storage or the condition of the target's multiply could not be read |

### multiply_guaranteed

```mach
pub fun multiply_guaranteed(a: *std.allocator.Allocator, isas: *Isas, b: *Build, op: Opcode, width: u32) res[bool, mirl.target.basis.Error]
```

whether the integer multiply `op` of `width` bits on build `b` runs in time independent of its operands under the
timing modes the build guarantees (`mirl.ct.guaranteed`), as a hard constant-time function holds it

### shifts

```mach
pub fun shifts(r: *Rule, from: *masc.core.state.Context, to: *masc.core.state.Context) bool
```

whether some expansion of rule `r` that `from` admits has a row with an operand whose role under `from` is not its
role under `to`, as an aarch64 fabs's destination is read under nep=on and not under nep=off

### admitted

```mach
pub fun admitted(r: *Rule, ctx: *masc.core.state.Context) bool
```

whether rule `r` is admitted under `ctx`, so selection may choose it

### may_select

```mach
pub fun may_select(r: *Rule, types: *mirl.ir.type.table.Table, register: u32, b: *Body, i: mirl.ir.id.Instruction) res[bool, mirl.ir.type.table.Error]
```

whether rule `r` may select instruction `i` of body `b`: its root is of the instruction's opcode and each type test of
the root's operands and results holds of the instruction's types, an operand of the first two read either way round
as a commuting root matches them. a test of another node is taken as holding, so the answer may be yes for a rule
selection never chooses for the instruction and is never no for one it may

