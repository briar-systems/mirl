[mirl](../../README.md) / [opt](../README.md) / [ifconvert](README.md) / **chain**

# mirl.opt.ifconvert.chain

the joining of a short-circuit chain of two branches into one branch on the and or the or of their conditions, where
the two test one window, so the join becomes one compare, or where the target tests a second comparison under the
flags of a first and each condition is one comparison (`Arithmetic.chained`), so neither's value is computed

only tests that are both public or both secret are joined. a join of one of each is secret, so a branch the source makes
on a public value would become one on a secret, and a pass after this one could not tell the public part of it

Source: [`src/opt/ifconvert/chain.mach`](../../../../src/opt/ifconvert/chain.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`movable`](#movable) | whether an instruction may move ahead of a branch: it runs where its result is not needed, touches no memory, never traps and is plain |
| [`joined`](#joined) | join the chain block `k` heads: its branch on `c1` enters, on one side, a link (`link`) whose branch on `c2` leaves on the other side for the block and the arguments the head's other side takes, `c1` and `c2` testing one window together (`mirl.opt.windows.one`), which algebraic simplification makes one compare, or, where `paired`, being one comparison each (`comparisons`), and both public or both secret |

---

## Functions

### movable

```mach
pub fun movable(d: *InstructionData) bool
```

whether an instruction may move ahead of a branch: it runs where its result is not needed, touches no memory, never
traps and is plain

| Parameter | |
| :--- | :--- |
| `d` | the instruction |
| **returns** | whether it may move |

### joined

```mach
pub fun joined(s: *Site, k: Block, paired: bool) res[bool, mirl.pass.refusal.Error]
```

join the chain block `k` heads: its branch on `c1` enters, on one side, a link (`link`) whose branch on `c2` leaves on
the other side for the block and the arguments the head's other side takes, `c1` and `c2` testing one window
together (`mirl.opt.windows.one`), which algebraic simplification makes one compare, or, where `paired`, being one
comparison each (`comparisons`), and both public or both secret. the link's instructions move ahead of the head's branch, which then branches on `c1 && c2` where the
shared side is the false one and `c1 || c2` where it is the true one, taking the link's other edge in place of its edge into the link, which goes. both paths that left
by the shared side still do, with the arguments they passed, and the one that passed both tests still leaves by the
link's other edge, so the branch decides as the two did, having computed the link's movable values on more paths

| Parameter | |
| :--- | :--- |
| `s` | the site the and or the or is made at |
| `k` | the head |
| `paired` | the target tests a second comparison under the flags of a first |
| **returns** | whether it joined a chain, or why the edit was refused |

