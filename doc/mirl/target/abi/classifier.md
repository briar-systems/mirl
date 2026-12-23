[mirl](../../README.md) / [target](../README.md) / [abi](README.md) / **classifier**

# mirl.target.abi.classifier

the loops of a classifier: every convention places a call's results and then
its arguments one value at a time, in order, and differs only in how one
value is placed. a classifier states what it has taken so far in a record of
its own, which its placement reads and updates, and does what its convention
does around the loop, as taking the register of a result's address before the
arguments or stating the stack area after them

Source: [`src/target/abi/classifier.mach`](../../../../src/target/abi/classifier.mach)

Uses types from [`mirl.target.abi.piece`](piece.md).

| Functions | |
| :--- | :--- |
| [`values`](#values) | place each value of `list` by `place` and close it |
| [`results`](#results) | place the results of a call of at most one result, as `values` does |
| [`arguments`](#arguments) | place the arguments of a call, as `values` does |
| [`by_reference`](#by_reference) | whether a result placed so far travels by reference, so the arguments take its address first |

---

## Functions

### values

```mach
pub fun values[S](s: *S, asg: *Assignment, v: *View, list: Slice[Value], result: bool, place: fun(*S, *Assignment, *View, Value, *Passing) err[mirl.target.abi.piece.Error]) err[mirl.target.abi.piece.Error]
```

place each value of `list` by `place` and close it

| Parameter | |
| :--- | :--- |
| `[S]` | the classifier's record of what it has taken |
| `s` | that record |
| `asg` | the assignment the values are added to |
| `v` | the call's view |
| `list` | the values, in order |
| `result` | whether they are results, arguments otherwise |
| `place` | adds one value's pieces and states how it travels |
| **returns** | ok, or the first error of placing or closing a value |

### results

```mach
pub fun results[S](s: *S, call: *Call, asg: *Assignment, place: fun(*S, *Assignment, *View, Value, *Passing) err[mirl.target.abi.piece.Error]) err[mirl.target.abi.piece.Error]
```

place the results of a call of at most one result, as `values` does

| Parameter | |
| :--- | :--- |
| `[S]` | the classifier's record of what it has taken |
| `s` | that record |
| `call` | the call |
| `asg` | the assignment the results are added to |
| `place` | adds one result's pieces and states how it travels |
| **returns** | ok, the refusal of more than one result, or the error of `values` |

### arguments

```mach
pub fun arguments[S](s: *S, call: *Call, asg: *Assignment, place: fun(*S, *Assignment, *View, Value, *Passing) err[mirl.target.abi.piece.Error]) err[mirl.target.abi.piece.Error]
```

place the arguments of a call, as `values` does

| Parameter | |
| :--- | :--- |
| `[S]` | the classifier's record of what it has taken |
| `s` | that record |
| `call` | the call |
| `asg` | the assignment the arguments are added to |
| `place` | adds one argument's pieces and states how it travels |
| **returns** | ok, or the error of `values` |

### by_reference

```mach
pub fun by_reference(asg: *Assignment) bool
```

whether a result placed so far travels by reference, so the arguments take its address first

| Parameter | |
| :--- | :--- |
| `asg` | the assignment holding the results |
| **returns** | whether any of them does |

