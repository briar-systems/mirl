[mirl](../README.md) / [verify](README.md) / **storage**

# mirl.verify.storage

the storage rule: every `slot.begin` and `slot.end` names an alloca of its
function, on every path from the entry a slot's markers alternate, a begin
where the slot is begun on no path and an end where it is begun on every
path, and every access through a slot's address, and every use that lets it
out, stands where the slot is begun on every path

begun on some path and begun on every path are the forward dataflows of
`mirl.ir.cfg.storage` over the graph view of the blocks the entry reaches.
a slot no marker names lasts the whole function and is not checked, and
neither is a block the entry does not reach.

a value carries a slot's address where it is the alloca's result, or is a
result an instruction that touches no memory derives from a value that
carries it, or is a block parameter an edge passes one to. what a row's
result may hold is the opcode table's (`carried`): every result but a truth
value, which holds no address, and a part taken from an aggregate or vector
whose type cannot hold one, which is a number kept beside the address. so a
step past it, by its base or its index, a `select`, an aggregate or vector
it is put in, a part of pointer type taken out, a change of type, a
declassify, a target op and integer arithmetic on it all carry it, and a
compare does not. a row the table does not know carries it, so a row added
later is checked until it says otherwise. forming a value touches no
storage, so it stands anywhere, as an address hoisted above a loop or an
aggregate built before the slot begins. every use by an instruction that
reads or writes memory (a load, store, copy or fill through the address, an
atomic, a call or an assembly block given it, a store of it as a value) and
every return of it stands where the slot is begun on every path, so on no
path is the slot not yet begun or already ended there, an access of no
bytes, as a copy of length zero, among them. a marker's operand is the slot
it marks.

a store of it as a value into a slot of the function's own frame, where
that slot's own address has not yet gone out on any path, does not let it
out: the frame slot keeps it, and what is kept goes out where the
frame slot's own address does, so the check stands there instead. a pass
that holds an aggregate in a slot writes the slot where the aggregate is
made, which may be before a slot whose address it holds begins, and lets it
out where the aggregate was used (`mirl.legal.aggregate`). a frame slot is
one whose every address the rule follows to it alone, through the same
carrying over every alloca, marked or not, and the addresses each keeps at
each point are a third forward dataflow: a store into it of a value carrying
a marked slot's address adds that slot, a copy into it from another frame
slot adds what that one keeps, and a marker of it empties it, since it holds
nothing defined past either. every use of a frame slot's address by an
instruction that touches memory, but as the address a load, store or fill
goes through or a copy's destination, or its source where the destination
is another frame slot, stands where each slot it keeps there is begun on
every path, so a call or a return given it, a store of it as a value and a
copy out of it to memory the rule does not follow are each checked for what
it keeps. each such use also lets the frame slot's address out for good,
and a store of a slot's address into it past that point is checked where
it stands, as one into memory the function does not own.

a value that may carry the addresses of two slots, or of a slot and
something else, is not checked: a parameter some edges pass one slot's
address and others another value, or a `select` between them. that is the
first limit. the second is an address kept in an integer part of an
aggregate or vector and taken out again, which is not traced. the third is
where an address goes once it is out: the verifier sees the call, store or
return that lets it out and nothing after, and an address read back out of
a frame slot by a load is not traced either. a call that is given it returns
before the next marker of the slot runs, so every access the callee makes
while it runs is inside the slot's storage, but an address stored, kept by a
callee or returned may be used after the slot ends, and keeping that from
happening is the producer's, as the ir spec's storage rule states.

cost: the values carrying an address rise through their uses, each at most
twice (to one slot, then to more than one), then a pass over the parameters
and selects finds those joined with something else, once for the marked
slots and once for every slot. the frame slots a store or copy may leave a
marked slot's address in are numbered, and only those take a place in the
keeping, solved over the reached blocks to a fixed point. the check is one
walk of the reached blocks with both dataflows' state, a test per operand of
each instruction that touches memory.

Source: [`src/verify/storage.mach`](../../../src/verify/storage.mach)

| Functions | |
| :--- | :--- |
| [`storage`](#storage) | every marker names an alloca of its function, a slot's markers alternate on every path, and every use of a slot's address stands inside its storage, as the module header says |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `STRAY` | `str` | `"a slot.begin or slot.end whose operand is no alloca of its function"` | the finding of a marker whose operand is no alloca of its function |
| `BEGUN` | `str` | `"a slot.begin where its slot may be begun already"` | the finding of a begin where its slot may be begun already |
| `UNBEGUN` | `str` | `"a slot.end where its slot may not be begun"` | the finding of an end where its slot may not be begun |
| `OUTSIDE` | `str` | `"a use of a slot's address where the slot may not be begun, on some path not yet begun or already ended"` | the finding of a use of a slot's address where the slot may not be begun |

## Functions

### storage

```mach
pub fun storage(run: *Run) err[Error]
```

every marker names an alloca of its function, a slot's markers alternate on
every path, and every use of a slot's address stands inside its storage, as
the module header says

