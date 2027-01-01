[mirl](../../README.md) / [opt](../README.md) / [ifconvert](README.md) / **choice**

# mirl.opt.ifconvert.choice

what a select costs the target in the place of a branch

a branch whose arms compute little costs its test and a jump, and a processor that guesses it well runs one arm. a
select of the two arms' values is worth the branch where the target chooses by an instruction. where it does not, the
choice is a blend of the two through a mask of the condition, and a float's goes through the integer registers as
well, a run of instructions every pass pays for whichever way the branch went. so a branch that would leave such a
select stays one.

the target states what it chooses by an instruction: integers and pointers by `Arithmetic.select`, and floats by
their format's native `select`, or by the mask a comparison leaves in their registers (`Held.masks`).

a target that chooses by an instruction still runs it on every path, as it does the arms' own. so a conversion is worth
the branch only while the instructions of its arms and the selects its join is left with stay within `WORTH`. an arm
that computes nothing and hands the join many values costs as many selects as the join makes of them, where the branch
costs a guess.

the address of a pair of loads, one in each arm, is chosen all the same (`mirl.opt.ifconvert.chosen`): the one load
left replaces two, and a walk that picks its next node by loaded data takes a branch no processor guesses.

three choices cost no such blend on any target. one between truths is logic of the condition (`mirl.opt.truth`). one
between a value and that value a step of one away is the sum of the value and the widened condition, which `make`
forms where the target has no instruction for the select. and one in an innermost loop whose lanes a unit of the
function's code holds is left to the vectoriser, which chooses by the lanes' mask and reads a loop of one block alone.

Source: [`src/opt/ifconvert/choice.mach`](../../../../src/opt/ifconvert/choice.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Choice`](#choice) | `rec` | what a select costs in one function |
| [`Weight`](#weight) | `rec` | what the conversion of one branch has run on every path, as the selects of its join are counted |

| Functions | |
| :--- | :--- |
| [`paired`](#paired) | whether the target of the build tests a second comparison under the flags of a first (`Arithmetic.chained`) |
| [`find`](#find) | what a select costs in the function of a visit |
| [`worth`](#worth) | whether a choice on `c` between `then` and `other`, two scalars of one type, is worth the branch that block `k` ends in |
| [`weight`](#weight-1) | the weight of a conversion whose arms hold `arms` instructions, before a select is counted |
| [`count`](#count) | count the select on `c` between `then` and `other`, two scalars of one type, in the weight of a conversion: the instructions the target states one takes for each word of it, none where it is logic of the condition or counted already |
| [`make`](#make) | make the choice on `c` between `then` and `other` at the site: the step of one from the other by the widened condition where the target has no instruction for the select, and otherwise the logic or the select `mirl.opt.truth.select` makes |

---

## Types

### Choice

```mach
pub rec Choice {
    unit:    *Unit;
    whole:   bool;
    looped:  Slice[u8];
    weighed: bool;
}
```

what a select costs in one function

| Field | Type | |
| :--- | :--- | :--- |
| `unit` | `*Unit` | the function and its run |
| `whole` | `bool` | the target chooses between integers, and between pointers, by an instruction |
| `looped` | `Slice[u8]` | per block, not zero where it stands in a loop that holds no other, empty where the target chooses between every value by an instruction or no loop of the function is vectorised |
| `weighed` | `bool` | a conversion is held to `WORTH`: on a register target, whose processor runs the code as it is made, and not where the function states that its loops run in vector form, which only a loop of one block does |

### Weight

```mach
pub rec Weight {
    total: usize;
    pairs: [WORTH]Pair;
    count: usize;
}
```

what the conversion of one branch has run on every path, as the selects of its join are counted

| Field | Type | |
| :--- | :--- | :--- |
| `total` | `usize` | the instructions of its arms and of the selects |
| `pairs` | `[WORTH]Pair` | the values of each select counted, so one the join takes twice is counted once |
| `count` | `usize` | how many those are, each at least an instruction of `total` |

## Functions

### paired

```mach
pub fun paired(c: *Context) res[bool, mirl.pass.refusal.Error]
```

whether the target of the build tests a second comparison under the flags of a first (`Arithmetic.chained`)

### find

```mach
pub fun find(u: *Unit, b: *Body, a: *std.allocator.Allocator) res[Choice, mirl.pass.refusal.Error]
```

what a select costs in the function of a visit

| Parameter | |
| :--- | :--- |
| `u` | the function and its run |
| `b` | its body |
| `a` | what holds the answer, for as long as it is read |
| **returns** | the costs, or why a condition or the function's loops could not be read |

### worth

```mach
pub fun worth(x: *Choice, s: *Site, k: Block, c: Value, then: Value, other: Value) res[bool, mirl.pass.refusal.Error]
```

whether a choice on `c` between `then` and `other`, two scalars of one type, is worth the branch that block `k` ends
in

| Parameter | |
| :--- | :--- |
| `x` | what a select costs in the function |
| `s` | the function |
| `k` | the block the choice would be made in |
| `c` | the condition |
| `then` | the value where it holds |
| `other` | the value where it does not |
| **returns** | whether it is, or why a type or a condition could not be read |

### weight

```mach
pub fun weight(arms: usize) Weight
```

the weight of a conversion whose arms hold `arms` instructions, before a select is counted

### count

```mach
pub fun count(x: *Choice, w: *Weight, s: *Site, c: Value, then: Value, other: Value) res[bool, mirl.pass.refusal.Error]
```

count the select on `c` between `then` and `other`, two scalars of one type, in the weight of a conversion: the
instructions the target states one takes for each word of it, none where it is logic of the condition or counted
already

| Parameter | |
| :--- | :--- |
| `x` | what a select costs in the function |
| `w` | the weight, which takes the select |
| `s` | the function |
| `c` | the condition |
| `then` | the value where it holds |
| `other` | the value where it does not |
| **returns** | false where the conversion is past `WORTH` with it, or why a type or a condition could not be read |

### make

```mach
pub fun make(x: *Choice, s: *Site, c: Value, then: Value, other: Value) res[Value, mirl.pass.refusal.Error]
```

make the choice on `c` between `then` and `other` at the site: the step of one from the other by the widened condition
where the target has no instruction for the select, and otherwise the logic or the select `mirl.opt.truth.select`
makes

| Parameter | |
| :--- | :--- |
| `x` | what a select costs in the function |
| `s` | the function and where the choice is made |
| `c` | the condition |
| `then` | the value where it holds |
| `other` | the value where it does not |
| **returns** | the chosen value, or why it could not be made |

