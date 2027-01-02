[mirl](../../../README.md) / [opt](../../README.md) / [vectorise](../README.md) / [nest](README.md) / **ahead**

# mirl.opt.vectorise.nest.ahead

the lanes of a nest that take turns at what runs after its inner loop, and what they may do ahead of their turns

the lanes run the inner loop together, and what its start and its trips read of the prefix before it (`needed`). all
else of their outer trips each lane runs in its turn, in the source's order, the lanes one after the other (`Turn`), so
the turns may store, call, trap and pass a value on from trip to trip as the source does.

the rule: what a lane does ahead of its turn, it does before the turns of the lanes ahead of it and before the rest of
its own, and the program may not tell. so ahead of the turns a lane does three things only.

- it computes. an operation that reads and writes nothing and cannot stop the program is seen by nobody
  (`mirl.opt.vectorise.nest.read.kept_back`).
- it goes round the inner loop. that loop steps by one up to a limit its header tests on every trip, so it ends,
  whatever other ways out it has, but it may take more trips than any program lives to see. so the lanes go round it no
  longer than the program itself does, which holds where the program comes to every outer trip a group of lanes runs
  (`mirl.opt.vectorise.nest.why.stopping`), so unless a turn ahead of one may stop the program or never come back. the
  fault of an access is not counted, as it may come before or after what the lanes do (doc/ir.md 6.1).
- it makes a plain load that no write of a turn may meet, whichever lane's (`met`). its fault is the one thing of it
  the program can see. the fault may come before or after any other plain access (doc/ir.md 6.1), so it holds no plain
  store of a turn back. anything else a turn does that is seen from outside comes first in the source: a trap, a call
  that may not return or that writes, a volatile, ordered or kept access (`seen`). where a turn holds one, the load
  must not fault at all, so its bytes are proved readable from their storage, and the lanes state no more of its
  address's alignment than is proved (`safe`). a load of one address on every outer trip is an exception, as the
  first lane makes it at the same point of its own trip as the source does, unless what is seen stands ahead of the
  inner loop.

where the lanes part (`mirl.opt.vectorise.nest.parting`) the rule stands and two things it leant on do not: the lanes'
inner loops end on different trips, and a lane may reach its turn with trips of its inner loop left.

- the lanes go round until all but one have left, so for a later lane's count where it is the longer one. a turn that
  may stop the program or never come back is refused wherever it does so. where all lanes run one count it may do so
  after the inner loop, as the program goes round as often in the first lane's trip before it comes to that.
- a lane past its last trip goes round with the others, doing what its source never does. so it only computes, nothing
  it computes may stop the program, and nobody reads it (`mirl.opt.vectorise.nest.parting.stray`). a load is made only
  where a lane still in makes it too, so it is of one address for all.
- the inner loop is part of the turn. what the lanes ran of it together is not run again, and what is left of it is
  run in the turn, so a load of it is one of the turn's own besides.
- the first lane may have left where another loads, so a load of one address in the inner loop is no exception any
  more. where a turn does what is seen, its bytes are proved as any other's are.

Source: [`src/opt/vectorise/nest/ahead.mach`](../../../../../src/opt/vectorise/nest/ahead.mach)

Uses types from [`mirl.pass.refusal`](../../../pass/refusal.md), [`mirl.target.remark`](../../../target/remark.md).

| Functions | |
| :--- | :--- |
| [`turn_of`](#turn_of) | read what each lane of a nest runs in its turn onto `nest.turn` |
| [`given_of`](#given_of) | list what each turn is given of the inner loop onto `turn.given` |
| [`turn_ways`](#turn_ways) | say how the values of the blocks the lanes take turns at differ by outer trip, where a store among them moves |
| [`needed`](#needed) | the instructions of the prefix the inner loop needs: each that gives what the loop is entered with or reads, or what another of them reads |
| [`ahead`](#ahead) | whether value `v` is made ahead of the inner loop and differs by outer trip, so what reads it as a vector reads one the lanes made of it there |
| [`lend`](#lend) | list what the inner loop reads as vectors of what is made ahead of it (`ahead`) onto `nest.lent`: an operand of an operation that differs by lane, and what a parameter of one value for each lane is passed |
| [`crossed`](#crossed) | why a turn and what the lanes do ahead of it may not change places, none where they may: the rule this module states |
| [`unkept`](#unkept) | the parameter of the inner loop a turn reads that no lane can keep for it, none where each can be kept: one each lane has a value of its own of lies in memory until the turn, and only a value of whole bytes does |

---

## Functions

### turn_of

```mach
pub fun turn_of(x: *Run, nest: *Nest) res[opt[mirl.target.remark.Cause], mirl.pass.refusal.Error]
```

read what each lane of a nest runs in its turn onto `nest.turn`

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest, its blocks known |
| **returns** | why the lanes may not take turns at it, none where nothing of its shape stands against it |

### given_of

```mach
pub fun given_of(x: *Run, nest: *Nest, turn: *Turn) res[opt[mirl.target.remark.Cause], mirl.pass.refusal.Error]
```

list what each turn is given of the inner loop onto `turn.given`. where the lanes part a turn may go round the rest of
the loop, so it takes every parameter, and what it needs of the trip its lane left on is the parting's (`Frozen`)

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest, how its lanes part known |
| `turn` | what each lane runs in its turn |
| **returns** | why a turn cannot be given what it reads, none where it can |

### turn_ways

```mach
pub fun turn_ways(x: *Run, nest: *Nest, turn: *Turn) err[mirl.pass.refusal.Error]
```

say how the values of the blocks the lanes take turns at differ by outer trip, where a store among them moves. one
read ahead of where it is said is carried, which holds nothing apart, and so is what an inner loop the lanes part in
passes on

### needed

```mach
pub fun needed(x: *Run, nest: *Nest) res[std.collections.map.Map[Instruction, bool], mirl.pass.refusal.Error]
```

the instructions of the prefix the inner loop needs: each that gives what the loop is entered with or reads, or what
another of them reads

### ahead

```mach
pub fun ahead(x: *Run, nest: *Nest, v: Value) bool
```

whether value `v` is made ahead of the inner loop and differs by outer trip, so what reads it as a vector reads one
the lanes made of it there

### lend

```mach
pub fun lend(x: *Run, nest: *Nest) err[mirl.pass.refusal.Error]
```

list what the inner loop reads as vectors of what is made ahead of it (`ahead`) onto `nest.lent`: an operand of an
operation that differs by lane, and what a parameter of one value for each lane is passed

### crossed

```mach
pub fun crossed(x: *Run, nest: *Nest, turn: *Turn, need: *std.collections.map.Map[Instruction, bool]) res[opt[mirl.target.remark.Cause], mirl.pass.refusal.Error]
```

why a turn and what the lanes do ahead of it may not change places, none where they may: the rule this module states

| Parameter | |
| :--- | :--- |
| `x` | the run |
| `nest` | the nest, its parts read |
| `turn` | what each lane runs in its turn |
| `need` | the instructions of the prefix the lanes run ahead (`needed`) |
| **returns** | why they may not, none where they may |

### unkept

```mach
pub fun unkept(x: *Run, nest: *Nest, turn: *Turn) opt[mirl.target.remark.Cause]
```

the parameter of the inner loop a turn reads that no lane can keep for it, none where each can be kept: one each lane has
a value of its own of lies in memory until the turn, and only a value of whole bytes does

