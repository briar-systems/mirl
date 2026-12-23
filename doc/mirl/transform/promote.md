[mirl](../README.md) / [transform](README.md) / **promote**

# mirl.transform.promote

shared slot promotion and expansion cost (doc/analysis/promotion.md)

Source: [`src/transform/promote.mach`](../../../src/transform/promote.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Reach`](#reach) | `tag` | the slots a walk takes, and what it does with one it cannot |

| Functions | |
| :--- | :--- |
| [`addressed`](#addressed) | whether a pointer type is an address the build's addressing model holds in memory, which merges and lives in memory as any value does |
| [`walk`](#walk) | promote the slots of one function a walk takes |
| [`size`](#size) | the size of a body as splitting and promotion leave it, which the inliner reads: its placed instructions but the markers of where a slot's storage begins and ends and the jumps `merged` counts, which make no code, leaving out each slot `taken` counts, with the accesses and member addresses it counts |
| [`taken`](#taken) | how many instructions splitting and promotion take out with the slot an alloca makes, one for the alloca and one for each access they replace by values, 0 where the slot stays in memory by the uses of its address |

---

## Types

### Reach

```mach
pub tag Reach: u8 {
    every;
    pointers;
}
```

the slots a walk takes, and what it does with one it cannot

| Case | Payload | |
| :--- | :--- | :--- |
| `every` |  | each slot of a scalar, pointer or vector type, leaving one it cannot take where it is |
| `pointers` |  | each slot of a pointer type with no representation in memory, refusing one it cannot take. a pointer that is an address under the build's model, as a physical one, stays in its slot |

## Functions

### addressed

```mach
pub fun addressed(c: *Context, ty: Type) bool
```

whether a pointer type is an address the build's addressing model holds in
memory, which merges and lives in memory as any value does

### walk

```mach
pub fun walk(u: *Unit, reach: Reach) res[bool, mirl.pass.refusal.Error]
```

promote the slots of one function a walk takes. the optimisation leaves a
slot it cannot take in memory, and the legalisation refuses it

| Parameter | |
| :--- | :--- |
| `u` | the function |
| `reach` | the slots it takes |
| **returns** | whether it changed the function, or why it refused it |

### size

```mach
pub fun size(m: *Module, b: *Body) res[usize, mirl.pass.refusal.Error]
```

the size of a body as splitting and promotion leave it, which the inliner reads: its placed instructions but the
markers of where a slot's storage begins and ends and the jumps `merged` counts, which make no code, leaving out each
slot `taken` counts, with the accesses and member addresses it counts. it models the two passes without their
merges, cuts or the layout, so a slot they keep for a merge at the entry, a secrecy that differs or a fill of part of
it is counted as taken

### taken

```mach
pub fun taken(m: *Module, b: *Body, alloca: *InstructionData) res[usize, mirl.pass.refusal.Error]
```

how many instructions splitting and promotion take out with the slot an alloca makes, one for the alloca and one for
each access they replace by values, 0 where the slot stays in memory by the uses of its address. a slot of a type
promotion takes goes where its address only loads and stores at its type and zero fills it. a structure goes where
its address, and each member address a `ptr.member` of it makes, only loads and stores at its own type, zero fills
from the slot's address or makes a member address, since splitting takes it apart into its members, legalisation
moves a structure value as its members in registers, and promotion takes each member. its member addresses go with
it. markers go with the slot and are counted by neither

