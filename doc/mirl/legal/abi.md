[mirl](../README.md) / [legal](README.md) / **abi**

# mirl.legal.abi

calls, entries and returns lowered to the pieces the calling convention
places them in

the placement is `mirl.legal.abi.passage`'s. a value that travels out is taken
apart by `mirl.legal.abi.outgoing` and one that travels in is rebuilt by
`mirl.legal.abi.incoming`, both over the piece forms of
`mirl.legal.abi.travel`, the memory moves of `mirl.legal.abi.memory` and the
state of `mirl.legal.abi.work`. this module rewrites each function's entry,
returns and calls.

the target's convention classifies every call at its signature and the
number of its named arguments, every function's entry and every return at
the function's own signature, once, and the pass rewrites each into piece
form. a call becomes `call.placed`, a return `ret.placed` and the entry's
parameters become its pieces, the body recording where each arrives. every
operand of piece form is a scalar of at most a register's width, its place,
scale and fill held as immediates, so nothing after the pass classifies
again and no later legalisation of types touches it.

an aggregate by value whose leaves each lie whole in one of its pieces, as
the passage states (`Direct`), and which is not marked secret, crosses with
no memory between. at the entry or after the call it is built from its
pieces by `insert` from a zero of its type, each leaf read out of its piece
by a shift, a truncation and a conversion to its type, and a byte of a piece
no leaf holds, its padding, is read by nothing. a use that stores it whole,
neither volatile nor kept, writes its pieces instead, each at its offset and
only over the bytes its members hold, so a value bound for memory is never
taken apart into its leaves, and none is built where no other use reads
it. a function that requires constant time writes its padding zero too
(`pad`). where it travels out and is
not loaded from memory, each piece is formed from the leaves `extract` takes
out of it, each leaf's bits moved to its offset in the piece and joined by
`or`, so its padding is zero. the aggregates legalisation reduces the chains
to the leaves after the pass.

memory carries the rest of what is not a scalar. a by-value aggregate is read
piece by piece from the memory it was loaded from, at the point it was loaded,
or from a stack slot it is stored to before the call. it is read at the call
instead when nothing between the load and the call in one block writes memory
but the argument area or the storage markers of another slot whose address
never escapes, as a call's result slot begun ahead of it is. one that lies
whole in the argument area, every piece a stack place one after the other,
travels as one block instead, as does a vector no register moves there
(`imaged`): the caller copies it to the area once, at the address
`arg.outgoing` gives, and the callee reads it where it lies, at the address
`arg.incoming` gives, so it has no piece in the signature and no register
carries its words. a value passed by reference is copied to a stack slot the
caller owns, and the piece is its address. a result returned by reference
lands in a slot whose address the caller passes, and the callee rebuilds an
incoming aggregate in a slot of its own, or reads the caller's copy of one by
reference, at each use, so a store of a parameter is a copy between memories,
and a slot it is stored to that nothing else writes is read in that memory
with no copy, by the handover's judgement (`mirl.transform.handover.lent`),
which the inliner reads an expanded call's argument in place by too. the
copies move whole words up to the target's bound and are one bulk copy past
it, and a piece whose size no integer has is read and written in the widest
words that fit it. a float piece of a size no format has travels as the
narrowest format that holds it, its bytes read and written as an integer's and
reinterpreted, as are a float's of a format the build holds no unit for, in a
register or in memory, which the half precision legalisation has already made
its encoding everywhere else. the reinterpretations into such a float that
meet that encoding are taken out after the pass (mirl.legal.recast). a vector
no unit holds travels as an aggregate does, so the run of the vector
legalisation after this pass takes apart its loads and stores and no vector it
cannot hold is left at a boundary. a bulk copy the target has no instruction
for is a loop the bulk legalisation makes after the pass (mirl.legal.bulk),
and a function that requires constant time copies in words at any size there
(mirl.transform.moves).

a result returned by reference is built in place where nothing can tell. in
the callee, a stack slot every return hands back whole, read just before it,
whose address goes nowhere but its own loads and stores, is the memory the
carrier addresses, so no return copies it. in the caller, a result whose one
use stores it whole is passed that store's destination as its address when
the destination is memory the callee cannot name by any other route: a part
of a stack slot whose address goes nowhere but its own accesses and storage
markers, or of the function's own carrier while the function has handed it
to nothing, since its caller gave it as such memory. any other keeps its slot
and the copy, since the callee may read the destination through an argument,
a global or a pointer it holds while it writes the result. every call's
destination is judged before any call is rewritten, since a callee handed
memory as its result address keeps that address nowhere. a copy between the
carrier's memory and memory of another root runs in either order, since the
caller gave the carrier as memory nothing else of the function reaches. both
judgements are the handover's (`mirl.transform.handover`), which the inliner
builds an expanded call's result in place by too.

a copy by reference is made each time the call or return it serves runs,
since a callee may write its copy and a return's path may pass the copy
another return makes to the result's slot: an aggregate is copied from the memory it was loaded from,
at the load, when the load is in the call's or return's block and so runs
once for each time that does, and any other value is stored whole just
ahead of the call or return. every piece is made where it dominates the
instruction it travels at. no copy is made of an argument loaded in the
call's block from a stack slot whose address went nowhere but its own
accesses and markers before any call was rewritten, still holding what was
loaded at the call, that nothing else the call takes reaches, and that no
path on from the call reads before the slot's storage ends or begins again
or the function returns (`given`, `handover.dies_past`): the call is handed
the slot itself, since nothing sees what the callee writes there.

the pass reads no value to decide anything: every load, store and copy it
makes follows from types and the convention alone, so it keeps constant
time. every piece of a secret value is marked secret, and every address the
pass forms, a slot, a pointer a value travels by reference through and an
offset past either, is as secret as its base alone, so a secret value moved
through memory forms no address from a secret.

a rebuilt value stands at every point the value it replaces did, so the
records that read the old one read it. an aggregate load the pass leaves
unused goes, and each variable bound to it is bound to the storage it read,
on the instruction that addresses that storage.

a variadic call under a row whose unnamed arguments are x64's words, as
arm64ec's, hands its callee the bytes of its stack words as one more piece,
in the row's size register. the address of the first word is no value of
the ir, so the call keeps its named count for the selection to set it.

what it refuses: a piece extended by a signedness the ir does not state, a
scalar split across pieces, and a piece in a register no piece type is made
for, each naming its value.

Source: [`src/legal/abi.mach`](../../../src/legal/abi.mach)

Uses types from [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`lower_added`](#lower_added) | lower function `f`, which a pass run after this one added to the module, whole, as the pass lowers each function: the bulk legalisation adds the shared routine of copies and fills where a function first calls it |
| [`lower_made`](#lower_made) | lower the calls a pass run after this one made in function `f`, which the pass lowered, as it lowers each call: the bulk legalisation calls the shared routine of copies and fills in place of a copy or fill |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ABI` | `Lowering` | `Lowering{...}` | the pass: it adds and removes instructions and entry parameters and never touches the graph |

## Functions

### lower_added

```mach
pub fun lower_added(c: *Context, b: *Build, f: Function) err[mirl.pass.refusal.Error]
```

lower function `f`, which a pass run after this one added to the module, whole, as the pass lowers each function:
the bulk legalisation adds the shared routine of copies and fills where a function first calls it

### lower_made

```mach
pub fun lower_made(c: *Context, b: *Build, f: Function, calls: Slice[Instruction]) err[mirl.pass.refusal.Error]
```

lower the calls a pass run after this one made in function `f`, which the pass lowered, as it lowers each call: the
bulk legalisation calls the shared routine of copies and fills in place of a copy or fill. such a call stores no
result and passes no aggregate, so it reads nothing the pass judged of the function's slots and results

