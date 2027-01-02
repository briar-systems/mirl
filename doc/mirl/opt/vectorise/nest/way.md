[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **way**

# mirl.opt.vectorise.nest.way

how each value of a nest differs from one outer trip to the next

a value is read from its operands in the order the trip makes them, so each is known where another reads it. the
inner loop's parameters read values made after them, so they are taken to move as what they start at does until a trip
passes them something that moves otherwise (`inner_ways`).

Source: [`src/opt/vectorise/nest/way.mach`](../../../../../src/opt/vectorise/nest/way.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`way_of`](#way_of) | how value `v` differs by outer trip: one the nest does not define is the same on every trip, and one not read yet is carried |
| [`say`](#say) | say how value `v` differs by outer trip |
| [`step_in`](#step_in) | what a value adds on each outer trip, zero for one that is the same, none for one that does neither |
| [`size_of`](#size_of) | the bytes a load or a store of a value of `ty` at `address` covers, none where the target does not lay it out |
| [`block_ways`](#block_ways) | say how the results of each instruction of block `k` differ by outer trip, in the order it runs them |
| [`outer_ways`](#outer_ways) | say how each parameter of the outer header differs by outer trip: the same where the latch passes it on, a step where it adds a constant, and carried otherwise |
| [`back_to`](#back_to) | what the branch ending block `from` passes block `to` by its first edge into it, nothing where it has none |
| [`inner_ways`](#inner_ways) | say how each value of the inner loop differs by outer trip, the prefix's known |

---

## Functions

### way_of

```mach
pub fun way_of(x: *Run, nest: *Nest, v: Value) Way
```

how value `v` differs by outer trip: one the nest does not define is the same on every trip, and one not read yet is
carried

### say

```mach
pub fun say(nest: *Nest, v: Value, w: Way) err[mirl.pass.refusal.Error]
```

say how value `v` differs by outer trip

### step_in

```mach
pub fun step_in(w: Way) opt[i64]
```

what a value adds on each outer trip, zero for one that is the same, none for one that does neither

### size_of

```mach
pub fun size_of(x: *Run, address: Value, ty: Type) opt[u64]
```

the bytes a load or a store of a value of `ty` at `address` covers, none where the target does not lay it out

### block_ways

```mach
pub fun block_ways(x: *Run, nest: *Nest, k: Block) err[mirl.pass.refusal.Error]
```

say how the results of each instruction of block `k` differ by outer trip, in the order it runs them

### outer_ways

```mach
pub fun outer_ways(x: *Run, ind: *Inductions, nest: *Nest) err[mirl.pass.refusal.Error]
```

say how each parameter of the outer header differs by outer trip: the same where the latch passes it on, a step where
it adds a constant, and carried otherwise

### back_to

```mach
pub fun back_to(b: *Body, from: Block, to: Block) Slice[Value]
```

what the branch ending block `from` passes block `to` by its first edge into it, nothing where it has none

### inner_ways

```mach
pub fun inner_ways(x: *Run, nest: *Nest) err[mirl.pass.refusal.Error]
```

say how each value of the inner loop differs by outer trip, the prefix's known. a header parameter moves as what it
is entered with does where what a trip passes it moves so too, whatever the others do, and otherwise it has one value
for each lane, as no step states both. a parameter only ever goes from the first to the second, so this ends

