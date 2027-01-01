[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **spread**

# mirl.opt.unroll.spread

a loop run as copies, one per trip: the plan the full form (`mirl.opt.unroll.full`, `mirl.opt.unroll.scan`) and
the lane form (`mirl.opt.lanes`) both make, and `run_spread`, which runs either (doc/analysis/unroll.md)

Source: [`src/opt/unroll/spread.mach`](../../../../src/opt/unroll/spread.mach)

Uses types from [`mirl.pass.analysis.induction`](../../pass/analysis/induction.md), [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Shape`](#shape) | `tag` | how the copies of a spread loop run |
| [`Spread`](#spread) | `rec` | a loop run as copies: the lane form, copied until every index into a slot its trips reach through the stepping parameter is a constant in each copy, so the slot can be taken out of memory (`mirl.opt.split`, `mirl.transform.promote`), or the full form, every trip copied |

| Functions | |
| :--- | :--- |
| [`held_in`](#held_in) | what copy `j` of a chain, or of the ring, knows of the stepping parameter |
| [`run_spread`](#run_spread) | run a loop as its spread plan says: a ring of copies, one per trip of a pass, that tests nothing and runs while a guard ahead of it finds a whole pass left, then a chain of copies, each testing as the loop did, that runs what is left, or where the trips are known, a chain of copies that runs them all and tests none |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MOST` | `u64` | `16` | the most trips one pass of the lane form's copies runs |
| `BUDGET` | `usize` | `4096` | the most instructions all the copies of a loop hold together, which bounds what the passes after them read and is no part of whether the copies pay |

## Types

### Shape

```mach
pub tag Shape: u8 {
    full;
    ring: Stay;
}
```

how the copies of a spread loop run

| Case | Payload | |
| :--- | :--- | :--- |
| `full` |  | a chain alone that runs every trip and tests none, the trips known |
| `ring` | `Stay` | a ring of copies that tests nothing, which a guard ahead of it enters while a whole pass is left, and a chain that runs the rest testing as the loop did; the relation the loop stays under, which the guard reads |

### Spread

```mach
pub rec Spread {
    loop:     u32;
    shape:    Shape;
    copies:   u64;
    bits:     u32;
    start:    u64;
    ct:       Counted;
    st:       mirl.pass.analysis.induction.Step;
    latch:    Block;
    entries:  std.collections.vector.Vector[Source];
    exits:    std.collections.vector.Vector[Block];
    indexes:  std.collections.vector.Vector[Value];
    accesses: std.collections.vector.Vector[Instruction];
    slots:    std.collections.vector.Vector[Instruction];
    taken:    bool;
}
```

a loop run as copies: the lane form, copied until every index into a slot its trips reach through the stepping
parameter is a constant in each copy, so the slot can be taken out of memory (`mirl.opt.split`, `mirl.transform.promote`),
or the full form, every trip copied. a scan knows the trips without a stepping parameter and uses none of `bits`,
`start`, `ct` or `st`

| Field | Type | |
| :--- | :--- | :--- |
| `loop` | `u32` | the loop, by its index in the loops analysis |
| `shape` | `Shape` | how its copies run |
| `copies` | `u64` | the trips one pass of the copies runs: the period of the indexes, or every trip where full |
| `bits` | `u32` | the low bits of the stepping parameter known on entry, its width where full |
| `start` | `u64` | those bits of it |
| `ct` | `Counted` | its count, its bound read off its compare as the loop stands (`mirl.opt.unroll.counted.standing`) |
| `st` | `mirl.pass.analysis.induction.Step` | its stepping parameter |
| `latch` | `Block` | its one latch |
| `entries` | `std.collections.vector.Vector[Source]` | every edge into its header from outside it |
| `exits` | `std.collections.vector.Vector[Block]` | every block its exits leave to, each entered from the loop alone |
| `indexes` | `std.collections.vector.Vector[Value]` | the index values each copy makes constant, none for a scan |
| `accesses` | `std.collections.vector.Vector[Instruction]` | the lane form's accesses of a slot the indexes reach it through, none where full |
| `slots` | `std.collections.vector.Vector[Instruction]` | the slot each of those reaches |
| `taken` | `bool` | whether the lane pass takes it, as some slot its accesses reach leaves memory (`mirl.opt.lanes.judge`) |

## Functions

### held_in

```mach
pub fun held_in(p: *Spread, j: u64) Known
```

what copy `j` of a chain, or of the ring, knows of the stepping parameter

| Parameter | |
| :--- | :--- |
| `p` | the plan |
| `j` | the copy, from zero |
| **returns** | the bits the plan knows on entry, moved by the steps ahead of the copy |

### run_spread

```mach
pub fun run_spread(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, p: *Spread, out: *std.collections.vector.Vector[Value]) res[bool, mirl.pass.refusal.Error]
```

run a loop as its spread plan says: a ring of copies, one per trip of a pass, that tests nothing and runs while a
guard ahead of it finds a whole pass left, then a chain of copies, each testing as the loop did, that runs what is
left, or where the trips are known, a chain of copies that runs them all and tests none. each copy's indexes are the
constants its trip reads, a value read after the loop is read through the blocks its exits leave to, and the loop
itself goes

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `p` | the plan, from `mirl.opt.unroll.full.full_of`, `mirl.opt.unroll.scan.scan_of` or `mirl.opt.lanes.lanes_of` |
| `out` | the values of the loop read after it (`mirl.transform.region.escaping`) |
| **returns** | whether it ran the loop so, or why it was refused |

