# Handover

a value handed over once, in either direction: the stack slot every return of a function hands back whole and the
store a call's result is handed to, which may be one memory, and the stack slot a function stores an aggregate
parameter whole into and the memory its argument lies in, which may be one memory too

a function that builds its result in a stack slot and returns it whole, read just before each return with nothing
touching memory in between, may build it in the memory its caller stores the result to instead, where the caller
stores it whole, with nothing touching memory between the call and the store, at an address that stands before the
call, aligned at least as the slot is, into memory the callee cannot name by any other route. then no copy of the
result is made on either side. the abi legalisation builds a result returned by reference so, the callee's slot
becoming the memory its carrier addresses only if the alignment the convention promises for the result is at
least the slot's. the caller may hand the store's destination as that address only if it meets the convention's
alignment (`mirl.legal.abi`). the inliner builds the result of a call it expands so, the callee's slot becoming the
destination (`mirl.opt.inline`). both judge by this module. a result stored whole so (`stored`) into memory the
callee may name keeps its slot and is copied out once, at each return of the inliner's copy.

what a program can observe changes in one place, and only by refinement. a byte of the result the callee never
writes, its padding or a member it leaves alone, was a byte of the slot no store reached, so the store of the whole
copied an unspecified value into the destination (the ir's rule that a load no store reaches gives an unspecified
value, any bit pattern, doc/ir.md). built in the destination, that byte holds what the destination held before.
that is one of the bit patterns the unspecified value could have been, so every behaviour the handed over result
gives the program could already have, and none is new.

memory the callee cannot name is a stack slot of the caller's whose address goes nowhere but its own accesses and
storage markers (`mirl.transform.ranges.contained`), which no argument, global or pointer reaches, or the caller's own
carrier, handed to nothing but its own accesses and the returns that hand it back, which its own caller gave as
memory the function cannot otherwise name.

an argument is the mirror. a function that stores an aggregate parameter whole into a stack slot and only reads the
slot otherwise (`lent`) may read the parameter in the memory the argument lies in instead, wherever that memory
holds the argument's bytes for as long as the slot is read. then the store, the slot and its markers go and no copy
is made. the abi legalisation reads so the memory the parameter arrived in, its caller's copy by reference, the
incoming area or the entry's own slot, which nothing writes after the entry (`mirl.legal.abi`). the inliner reads so
the memory a call's argument was loaded from, just before the call with nothing touching memory in between, where
the copy of the callee cannot write that memory (`unwritten`): it is memory the callee cannot name, or the callee
writes no memory but its own stack slots and calls nothing that writes any (`mirl.opt.inline`). a callee that writes
its slot, or one that may write the argument's memory while the slot is read, keeps the slot, and the inliner fills
it with one copy of that memory made where the parameter is stored (`own_before`), which the aggregate legalisation
moves from memory to memory as it moves the abi's copy by reference (`mirl.legal.aggregate`), never through the
registers of the parameter's leaves. so a callee that writes its parameter writes its own copy, and the caller's
writes of the argument's memory never change what the callee reads.

the argument side changes nothing a program can observe. the slot held the argument's bytes from the store on, and
the memory read in its place holds the same bytes at every read. a read of the slot before the store read bytes no
store reached, an unspecified value, which the argument's bytes are one of.

cost: per return or call, a walk of the instructions between the load or the call and the return or the store, in
one block. per argument, a walk of the uses of the slot it is stored to and, where the callee may name the
argument's memory, of the callee's instructions.
