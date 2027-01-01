[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **price**

# mirl.opt.vectorise.price

what a trip of a loop takes in instructions, as it is and at the lanes of a level

an operation takes what its row states (`mirl.target.vector.Price`): a step of a level takes its packed length for each
run of lanes the vector legalisation takes it over, and the operation of the trip it stands for its scalar length. a
load and a store take one instruction, a vector's one for each piece it is held in. the branch back and the step of the
index are left out of both, since either loop has them.

Source: [`src/opt/vectorise/price.mach`](../../../../src/opt/vectorise/price.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`unmade`](#unmade) | whether a step takes no instruction or register of its own: it gives the bits it reads, or it is a comparison, which is counted with the extension of its mask |
| [`scalar_trip`](#scalar_trip) | the instructions one trip of the loop takes as it is |
| [`pieces`](#pieces) | the pieces a vector of `c` lanes of a type is held in |
| [`step_length`](#step_length) | the instructions step `k` of a plan takes, none where it is the same vector each trip (`settled`) |
| [`vector_trip`](#vector_trip) | the instructions one trip of a level takes over all its lanes |

---

## Functions

### unmade

```mach
pub fun unmade(code: Opcode) bool
```

whether a step takes no instruction or register of its own: it gives the bits it reads, or it is a comparison, which is
counted with the extension of its mask

### scalar_trip

```mach
pub fun scalar_trip(x: *Run, acc: *Accesses) res[u64, mirl.pass.refusal.Error]
```

the instructions one trip of the loop takes as it is

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `acc` | the loads, stores and operations of a trip |
| **returns** | how many, or why a condition could not be read |

### pieces

```mach
pub fun pieces(x: *Run, ty: Type, c: u32) res[u64, mirl.pass.refusal.Error]
```

the pieces a vector of `c` lanes of a type is held in

### step_length

```mach
pub fun step_length(x: *Run, n: u32, p: *Plan, k: usize) res[u64, mirl.pass.refusal.Error]
```

the instructions step `k` of a plan takes, none where it is the same vector each trip (`settled`). a comparison is
counted with the extension of its mask, the step after it

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `n` | the loop's number |
| `p` | the plan |
| `k` | the step's position |

### vector_trip

```mach
pub fun vector_trip(x: *Run, n: u32, acc: *Accesses, lv: *Level) res[u64, mirl.pass.refusal.Error]
```

the instructions one trip of a level takes over all its lanes

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `n` | the loop's number |
| `acc` | the loads, stores and exits of a trip |
| `lv` | the level, its steps planned and its slid loads known |
| **returns** | how many, or why a condition could not be read |

