[mirl](../../README.md) / [opt](../README.md) / [unroll](README.md) / **chain**

# mirl.opt.unroll.chain

the reductions a loop the pair form takes carries, which a pass of its copies keeps as one chain per copy and combines
where the loop leaves (doc/analysis/unroll.md, the reduction ring)

Source: [`src/opt/unroll/chain.mach`](../../../../src/opt/unroll/chain.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md), [`mirl.transform.region`](../../transform/region.md).

| Type | | |
| :--- | :--- | :--- |
| [`Chain`](#chain) | `rec` | a reduction a counted loop carries, which a pass of its copies keeps as one chain per copy: a header parameter, no stepping one, whose one reader in the loop is an operation combining it with one other value that regroups (`mirl.transform.reduction.reduction_of`), the operation's result read in the loop by nothing but the branch back, passing it in the parameter's place, and either read otherwise only by edges leaving the loop |
| [`Held`](#held) | `rec` | one chain of a pass loop as the copy that keeps the test holds it: the values of the chains at its header, the parameter first, and its own result |

| Functions | |
| :--- | :--- |
| [`chains_of`](#chains_of) | the chains a loop the pair form takes carries (`Chain`), each read after the loop |
| [`join_held`](#join_held) | take off the chains a pass keeps as one: those a register holds across a call every trip makes |
| [`split_chains`](#split_chains) | split each chain of a pass loop into one per copy (`Chain`): every copy's header takes a parameter per chain but the first, copy j's operation reads chain j in place of the parameter, and its branch on passes chain j its result and every other chain on as it found it |
| [`combine_chains`](#combine_chains) | move each edge leaving the pass loop from the kept copy that passes a value of a chain through a block of its own that combines the chains and passes the whole reduction on (`combined`) |

---

## Types

### Chain

```mach
pub rec Chain {
    index:  u32;
    op:     Instruction;
    reduce: Opcode;
}
```

a reduction a counted loop carries, which a pass of its copies keeps as one chain per copy: a header parameter, no
stepping one, whose one reader in the loop is an operation combining it with one other value that regroups
(`mirl.transform.reduction.reduction_of`), the operation's result read in the loop by nothing but the branch back,
passing it in the parameter's place, and either read otherwise only by edges leaving the loop. copy j of a pass
combines into chain j, a parameter of every copy's header, the first copy's chain the parameter itself and every
other one starting at the operation's identity, so the chains of trips one after another run side by side, and an
edge leaving the pass loop passes the chains combined where it passed one

| Field | Type | |
| :--- | :--- | :--- |
| `index` | `u32` | the parameter's position among the header's |
| `op` | `Instruction` | the operation |
| `reduce` | `Opcode` | the reduction of its partial results (`mirl.transform.reduction.reduction_of`) |

### Held

```mach
pub rec Held {
    held:   Slice[Value];
    result: Value;
    own:    usize;
}
```

one chain of a pass loop as the copy that keeps the test holds it: the values of the chains at its header, the
parameter first, and its own result

| Field | Type | |
| :--- | :--- | :--- |
| `held` | `Slice[Value]` | the chains' values at the kept copy's header, `ways` of them, the first the loop's own parameter |
| `result` | `Value` | the kept copy's result, which replaced its chain's value |
| `own` | `usize` | the chain the kept copy combines into |

## Functions

### chains_of

```mach
pub fun chains_of(x: *mirl.transform.region.Run, l: *Loops, ind: *Inductions, n: u32, out: *std.collections.vector.Vector[Chain]) err[std.allocator.Error]
```

the chains a loop the pair form takes carries (`Chain`), each read after the loop

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `ind` | their inductions |
| `n` | the loop, which has one latch |
| `out` | the list the chains go on |
| **returns** | ok, or the allocator's refusal |

### join_held

```mach
pub fun join_held(x: *mirl.transform.region.Run, l: *Loops, n: u32, chains: *std.collections.vector.Vector[Chain]) err[mirl.pass.refusal.Error]
```

take off the chains a pass keeps as one: those a register holds across a call every trip makes. a trip that calls and
returns takes longer than one operation on registers, so no copy waits for the chain and one of its own is only more to
hold across the call. a chain no register is preserved for goes through memory on every trip, which is what the next one
waits for, and stays split

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop marked |
| `l` | the function's loops |
| `n` | the loop |
| `chains` | the chains it carries |
| **returns** | ok, or why what a call preserves could not be read |

### split_chains

```mach
pub fun split_chains(x: *mirl.transform.region.Run, chains: *std.collections.vector.Vector[Chain], head: Block, latch: Block, maps: *Remap, ways: usize, keep: usize, held: *std.collections.vector.Vector[Held], starts: *std.collections.vector.Vector[Value]) err[mirl.pass.refusal.Error]
```

split each chain of a pass loop into one per copy (`Chain`): every copy's header takes a parameter per chain but the
first, copy j's operation reads chain j in place of the parameter, and its branch on passes chain j its result and
every other chain on as it found it. the first copy's header is entered from outside the pass loop with each new
chain at the identity. a value binding record of a chain reads nothing from then on, as it would give one part of the
reduction for the whole

| Parameter | |
| :--- | :--- |
| `x` | the run over the function |
| `chains` | the chains the loop carries |
| `head` | the loop's header |
| `latch` | its one latch |
| `maps` | the map of each copy, `ways` of them, the copies already joined in a ring |
| `ways` | the copies a pass runs |
| `keep` | the copy that keeps the test |
| `held` | the list each chain's values at the kept copy go on, one per chain |
| `starts` | the list the new chains' starts go on, `ways - 1` per chain, in the order the first copy's header takes them |
| **returns** | ok, or why it was refused |

### combine_chains

```mach
pub fun combine_chains(x: *mirl.transform.region.Run, chains: *std.collections.vector.Vector[Chain], held: *std.collections.vector.Vector[Held], kept: *Remap, blocks: Slice[u32]) err[mirl.pass.refusal.Error]
```

move each edge leaving the pass loop from the kept copy that passes a value of a chain through a block of its own
that combines the chains and passes the whole reduction on (`combined`)

| Parameter | |
| :--- | :--- |
| `x` | the run over the function, the loop and its copies marked |
| `chains` | the chains the loop carries |
| `held` | each chain as the kept copy holds it, from `split_chains` |
| `kept` | the map of the copy that keeps the test |
| `blocks` | the loop's blocks |
| **returns** | ok, or why it was refused |

