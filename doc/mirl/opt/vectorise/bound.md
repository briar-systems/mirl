[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **bound**

# mirl.opt.vectorise.bound

the handover from a vector form to the scalar loop it stands for: whether the code enters that loop or passes it by
(`go_on`), and the value binding records of the loop on the way

the vector form works on many trips at once, so a variable the loop binds has no one value while it runs, and the
records that bound it stand in the scalar loop, which may never run. so the code that enters the vector form states
each such variable unavailable, and code that passes the scalar loop by states what its header would have.

Source: [`src/opt/vectorise/bound.mach`](../../../../src/opt/vectorise/bound.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`hide`](#hide) | state every variable the loop binds unavailable at the builder's point, from which the vector form runs |
| [`hide_block`](#hide_block) | the same for the records of block `k` |
| [`go_on`](#go_on) | go on from the vector form, at the builder's point: past the loop where that form ran every trip and nothing else enters the header, else into the header |

---

## Functions

### hide

```mach
pub fun hide(st: *Site, s: *Shape)
```

state every variable the loop binds unavailable at the builder's point, from which the vector form runs

### hide_block

```mach
pub fun hide_block(st: *Site, k: Block)
```

the same for the records of block `k`

### go_on

```mach
pub fun go_on(x: *Run, st: *Site, s: *Shape, leave: Slice[Value], done: bool) res[bool, mirl.pass.refusal.Error]
```

go on from the vector form, at the builder's point: past the loop where that form ran every trip and nothing else
enters the header, else into the header

| Parameter | |
| :--- | :--- |
| `x` | pass state |
| `st` | the site, whose block the jump ends |
| `s` | the loop |
| `leave` | what the header is passed |
| `done` | whether every trip has run and no other edge enters the header |
| **returns** | whether the loop is passed by, and `mirl.opt.vectorise.tail.passed_by` must take it out once the site is done, false where the header is entered, or the allocator's refusal |

