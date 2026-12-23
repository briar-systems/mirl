[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **copies**

# mirl.opt.unroll.copies

the edits every form of the unroller makes on the copies of a loop it made with `mirl.ir.cfg.copy.region`: finding a
copy, turning a copy's test into a jump, and reading a value of the loop after it

Source: [`src/opt/unroll/copies.mach`](../../../../src/opt/unroll/copies.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Functions | |
| :--- | :--- |
| [`route`](#route) | make a value of the loop read after it through a new parameter of the block its one exit leaves to: each edge leaving the loop passes the value, and each leaving a copy passes the copy's value |
| [`drop_test`](#drop_test) | turn a copy's test into a jump along its edge into the copies, so the copy runs on to the next one |
| [`leave`](#leave) | turn a copy's test into a jump along its edge out of the loop and its copies, so the copy only leaves |
| [`copied`](#copied) | the copy of a block of the loop |

---

## Functions

### route

```mach
pub fun route(x: *mirl.transform.region.Run, exit: Block, first: usize, v: Value, twin: Value) res[Value, mirl.pass.refusal.Error]
```

make a value of the loop read after it through a new parameter of the block its one exit leaves to: each edge
leaving the loop passes the value, and each leaving a copy passes the copy's value

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop and its copies marked |
| `exit` | the block the loop's exits leave to |
| `first` | the first block the copies made |
| `v` | the value of the loop |
| `twin` | the copies' value in its place |
| **returns** | the new parameter, which the caller reroutes the reads after the loop to (`mirl.transform.region.reroute`) |

### drop_test

```mach
pub fun drop_test(x: *mirl.transform.region.Run, k: Block, first: usize) err[mirl.pass.refusal.Error]
```

turn a copy's test into a jump along its edge into the copies, so the copy runs on to the next one

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `k` | the copy's block that tests |
| `first` | the first block the copies made |
| **returns** | ok, or refused where the test has no edge into the copies |

### leave

```mach
pub fun leave(x: *mirl.transform.region.Run, k: Block) err[mirl.pass.refusal.Error]
```

turn a copy's test into a jump along its edge out of the loop and its copies, so the copy only leaves

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop and its copies marked |
| `k` | the copy's block that tests |
| **returns** | ok, or refused where the test has no edge out of the loop |

### copied

```mach
pub fun copied(r: *Remap, k: Block) res[Block, mirl.pass.refusal.Error]
```

the copy of a block of the loop

| Parameter | |
| :--- | :--- |
| `r` | the map of one copy |
| `k` | the block of the loop |
| **returns** | the copy's block, or refused where the map holds none |

