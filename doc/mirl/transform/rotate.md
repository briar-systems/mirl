[mirl](../README.md) / [transform](README.md) / **rotate**

# mirl.transform.rotate

native rotate support

Source: [`src/transform/rotate.mach`](../../../src/transform/rotate.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`native`](#native) | whether a scalar rotate of `bits` runs natively on a build of a target, as its capabilities state |
| [`runs`](#runs) | whether a rotate of a value of `lane` runs natively in function `f`: a scalar's as `native` states, and a vector's where a vector unit the function's code meets packs the rotate at its lanes as its rows state (`mirl.transform.packs.served_whole`) |

---

## Functions

### native

```mach
pub fun native(caps: *Capabilities, basis: opt[*Basis], bits: u32) res[bool, mirl.pass.refusal.Error]
```

whether a scalar rotate of `bits` runs natively on a build of a target, as its capabilities state

| Parameter | |
| :--- | :--- |
| `caps` | the target's declarations |
| `basis` | the build's basis, none when it has none |
| `bits` | the rotate's width |
| **returns** | whether it runs natively, or why the condition could not be read |

### runs

```mach
pub fun runs(c: *Context, f: Function, code: Opcode, lane: Lane) res[bool, mirl.pass.refusal.Error]
```

whether a rotate of a value of `lane` runs natively in function `f`: a scalar's as `native` states, and a vector's
where a vector unit the function's code meets packs the rotate at its lanes as its rows state
(`mirl.transform.packs.served_whole`)

| Parameter | |
| :--- | :--- |
| `c` | the run |
| `f` | the function the rotate is of |
| `code` | the rotate, left or right |
| `lane` | the integer lane of the value rotated |
| **returns** | whether it runs natively, or why the target could not be read |

