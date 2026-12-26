[mirl](../../README.md) / [legal](../README.md) / [abi](README.md) / **incoming**

# mirl.legal.abi.incoming

a value rebuilt from the pieces it traveled in by, a parameter at the entry
or a result after its call, and an aggregate parameter then read where it is
used

Source: [`src/legal/abi/incoming.mach`](../../../../src/legal/abi/incoming.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`receive_types`](#receive_types) | the types of the pieces of one value that travels in, at the end of out, with their places |
| [`rebuild`](#rebuild) | rebuild one value that traveled in from its pieces, at the builder |
| [`stored_whole`](#stored_whole) | write each piece of `v`, a value that arrives with no memory between, where a use stores it whole: the bytes its members hold of each piece at their offsets past the store's address (`write_piece`), with the store's flags and secrecy, and its padding zero in a function that requires constant time (`pad`) |
| [`stored_in_pieces`](#stored_in_pieces) | whether a store of `v`, a value that travels in, whole writes its pieces (`stored_whole`): one that arrives with no memory between (`direct`), and a vector that travels one lane a piece and is not marked secret, as `direct_for` keeps a secret's bytes on the memory path |
| [`home_for`](#home_for) | the slot a value that travels in is rebuilt in, or none when it needs none, as one that arrives with no memory between or one by reference whose declaration `held` states it public or secret whole |
| [`at_uses`](#at_uses) | an aggregate that traveled in read where it is used: a load of the memory it was rebuilt from, the caller's copy for one by reference and the entry's own slot for one by value, just before each instruction that uses it, stated as the load at the entry is |

---

## Functions

### receive_types

```mach
pub fun receive_types(w: *Work, side: Side, ty: Type, passed: Passed, asg: *Assignment, out: *Vector[Type], places: *Vector[Placed]) err[mirl.pass.refusal.Error]
```

the types of the pieces of one value that travels in, at the end of out,
with their places

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `side` | which value it is, for a refusal |
| `ty` | the type it crosses as |
| `passed` | how the value travels |
| `asg` | the assignment its pieces are in |
| `out` | the piece types |
| `places` | where each travels |
| **returns** | nothing, or why it was refused |

### rebuild

```mach
pub fun rebuild(w: *Work, bld: *Builder, ty: Type, passed: Passed, direct: bool, asg: *Assignment, home: opt[Value], pieces: Slice[Value], held: Secrecy) res[Value, mirl.pass.refusal.Error]
```

rebuild one value that traveled in from its pieces, at the builder

| Parameter | |
| :--- | :--- |
| `direct` | whether it arrives with no memory between, built by `insert` |
| `home` | the slot an aggregate by value is rebuilt in otherwise |
| `pieces` | its piece values, one per piece of passed |
| `held` | how the reads of a copy by reference are stated, as the declaration states the parameter it carries, whose copy the caller made of a value of its type |

### stored_whole

```mach
pub fun stored_whole(w: *Work, v: Value, passed: Passed, asg: *Assignment, pieces: Slice[Value]) res[bool, mirl.pass.refusal.Error]
```

write each piece of `v`, a value that arrives with no memory between, where a use stores it whole: the bytes its
members hold of each piece at their offsets past the store's address (`write_piece`), with the store's flags and
secrecy, and its padding zero in a function that requires constant time (`pad`). the twin of a piece read in one
load from the memory a value that travels out was loaded from, so a value bound for memory is never taken apart into
its leaves to be written back. a volatile or kept store keeps its leaves. answers whether any use is left

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `v` | the value |
| `passed` | how the value travels |
| `asg` | the assignment its pieces are in |
| `pieces` | its piece values, one per piece of passed |
| **returns** | whether a use of the value is left |

### stored_in_pieces

```mach
pub fun stored_in_pieces(w: *Work, v: Value, passed: Passed, asg: *Assignment, direct: bool) res[bool, mirl.pass.refusal.Error]
```

whether a store of `v`, a value that travels in, whole writes its pieces (`stored_whole`): one that arrives with no
memory between (`direct`), and a vector that travels one lane a piece and is not marked secret, as `direct_for` keeps
a secret's bytes on the memory path

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `v` | the value |
| `passed` | how the value travels |
| `asg` | the assignment its pieces are in |
| `direct` | whether it arrives with no memory between, as `Direct` states |
| **returns** | whether it does |

### home_for

```mach
pub fun home_for(w: *Work, ty: Type, passed: Passed, asg: *Assignment, direct: bool, held: Secrecy) res[opt[Value], mirl.pass.refusal.Error]
```

the slot a value that travels in is rebuilt in, or none when it needs none,
as one that arrives with no memory between or one by reference whose
declaration `held` states it public or secret whole

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `ty` | its type |
| `passed` | how the value travels |
| `asg` | the assignment its pieces are in |
| `direct` | whether it arrives with no memory between, as `Direct` states |
| `held` | what a declaration states of its secrecy |
| **returns** | the slot, or none |

### at_uses

```mach
pub fun at_uses(w: *Work, v: Value, held: Secrecy) err[mirl.pass.refusal.Error]
```

an aggregate that traveled in read where it is used: a load of the memory it
was rebuilt from, the caller's copy for one by reference and the entry's own
slot for one by value, just before each instruction that uses it, stated as
the load at the entry is. nothing in the callee writes that memory after the
entry, so each load reads what the entry's would have, and a store of the
value is a copy between memories with no aggregate held across the body. a
slot the value is stored to and only read from otherwise is that memory
(`read_in_place`), with no copy, and a member the value is taken apart for
by `extract` is a load of that member alone (`member_read`). the load at the
entry goes once unused, and a variable bound to it is described in the memory. `held` is what the
declaration states of the parameter's bytes

| Parameter | |
| :--- | :--- |
| `w` | the function's work |
| `v` | the parameter as it was rebuilt |
| `held` | what the declaration states of its bytes |
| **returns** | nothing, or why it was refused |

