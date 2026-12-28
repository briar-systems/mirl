[mirl](../README.md) / [opt](README.md) / **switch**

# mirl.opt.switch

switch recognition: a chain of tests of one value against constants becomes one multi-way branch

a test is `eq(x, k)`, k a constant integer of at most 64 bits and x no constant, or a range of at most `WIDEST`
values, `x <=u n`, `x <u n` or either of `x + c`, which is a case for each value it holds: an arm of two adjacent
values reaches the pass as one. a range that wraps at the width is none, as its ends are too far apart for a table.
a branch the target makes no table of tests a run of cases as the range it came from (`mirl.legal.chain`), so taking
a range apart costs it nothing.
a chain starts at a block ending in `cbr` on a test of x and goes on through the block its false edge enters while
that block takes no parameter, is entered by that edge alone, and holds nothing but a test of the same x, read by its
`cbr` alone, and that `cbr`. the chain's tests become one `switch x`, each case a value's bits read unsigned at x's
width, to the target its test branched to, and the last false edge is the switch's first. the blocks the chain passed
through are erased, and so is the first test where nothing else reads it. a value tested again later is never held
there, so it adds no case. the cases are put in increasing order, which changes no outcome, since no two are equal.

the rule by which a chain is left alone: it is fewer than three tests, since a switch of two lowers to the same
two compares. a test of another value, a wider range, a block that holds anything else, takes a parameter or is
entered from elsewhere ends the chain before it, and may start a chain of its own. a test marked kept or volatile
is no link of a chain, and a test of a secret is one as any other is, since the pass skips every function a secrecy
mark binds in (`mirl.ir.module.secret_in`). an edge into a block that an earlier edge of the switch enters
with other arguments ends the switch before its test, since a structured target's multi-way form gives one block
one set of arguments however many cases reach it, and the switch's last tests are dropped until the first edge
agrees with every earlier one. the tests after it go on as a switch of their own, the first one's first edge
entering it, and where the tests before the disagreement are too few for one, the first of them is left as it was
and the rest are tried from the second on.

a chain whose every arm only hands constants to one block is a table of them before this pass meets it, where the
target makes one (`mirl.opt.tabulate`).

the pass reads only the bodies' own predecessor lists, so it needs no analysis. it makes a branch on a value that
a constant-time function may hold secret, and a dense switch becomes a table jump on a register target, so it
breaks constant time (section 5 rule 2) and every function that requires it is skipped.

Source: [`src/opt/switch.mach`](../../../src/opt/switch.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Test`](#test) | `rec` | one test of a block's end: its compare, its branch and the values it holds at the selector's width |
| [`Dispatch`](#dispatch) | `rec` | a dispatch: a multi-way branch, or the chain of tests one is made from, whose cases enter more than one block and that the target takes through a table |

| Functions | |
| :--- | :--- |
| [`dispatch_of`](#dispatch_of) | the dispatch a block ends in |
| [`chain_at`](#chain_at) | the tests of the chain that starts at block `k`, each the false edge of the one before enters |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SWITCH` | `Pass` | `Pass{...}` | the pass: it removes blocks and edges |

## Types

### Test

```mach
pub rec Test {
    offset:   Instruction;
    compare:  Instruction;
    branch:   Instruction;
    selector: Value;
    low:      u64;
    count:    u64;
}
```

one test of a block's end: its compare, its branch and the values it holds at the selector's width

| Field | Type | |
| :--- | :--- | :--- |
| `offset` | `Instruction` | the `add` a range is tested through, NO_INSTRUCTION for none |
| `compare` | `Instruction` | the comparison |
| `branch` | `Instruction` | the `cbr` on it |
| `selector` | `Value` | the value tested |
| `low` | `u64` | the first value's bits, read unsigned |
| `count` | `u64` | how many values from it on the test holds |

### Dispatch

```mach
pub rec Dispatch {
    selector: Value;
    arms:     Slice[Block];
}
```

a dispatch: a multi-way branch, or the chain of tests one is made from, whose cases enter more than one block and that
the target takes through a table

| Field | Type | |
| :--- | :--- | :--- |
| `selector` | `Value` | the value it branches on |
| `arms` | `Slice[Block]` | the blocks its cases enter, in their order, and last the one every other value enters, a block several enter once for each |

## Functions

### dispatch_of

```mach
pub fun dispatch_of(s: *Site, t: *Target, k: Block) res[opt[Dispatch], mirl.pass.refusal.Error]
```

the dispatch a block ends in

| Parameter | |
| :--- | :--- |
| `s` | the site, whose scratch storage holds the arms |
| `t` | the target |
| `k` | the block whose end is asked of |
| **returns** | the dispatch, none where the block ends in none or stands inside a chain |

### chain_at

```mach
pub fun chain_at(s: *Site, k: Block, into: *std.collections.vector.Vector[Test]) err[mirl.pass.refusal.Error]
```

the tests of the chain that starts at block `k`, each the false edge of the one before enters

| Parameter | |
| :--- | :--- |
| `s` | the site, whose scratch storage holds them |
| `k` | the block, not erased |
| `into` | where they go, none where the block ends in no test or stands inside a chain |
| **returns** | ok, or why the body or the storage refused |

