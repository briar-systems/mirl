[mirl](../README.md) / **legal**

# mirl.legal

| Module | |
| :--- | :--- |
| [`abi`](abi.md) | calls, entries and returns lowered to the pieces the calling convention places them in |
| [`address`](address.md) | typed address folding: an address a row forms from the type it walks becomes the byte offset the target's data layout gives, added to the address it starts at |
| [`aggregate`](aggregate.md) | aggregate values taken apart into the scalars they hold, so selection never meets one |
| [`atomics`](atomics.md) | atomic updates refused, named, on a build that cannot make them |
| [`available`](available.md) | the end of available bodies: each function whose body is a copy of another module's definition (`FunctionData.available`) becomes the declaration it stands for |
| [`bridge`](bridge.md) | the thunks and checks a convention whose code shares an image with code of another needs, as arm64ec's shares x64's |
| [`bulk`](bulk.md) | a copy or fill the target cannot do as it stands, made of what it can |
| [`byteswap`](byteswap.md) | byte swaps of a single byte, taken out |
| [`chain`](chain.md) | multi-way branches as compare chains or indexed tables: a branch on a selector's cases becomes a test of each run of cases in turn, or a branch on the selector's distance from its least case where the target's tables admit it |
| [`floats`](floats.md) | float forms: the float operations a held format computes no native form of, built from the ones every held format has |
| [`half`](half.md) | formats the build holds no unit for, computed in a wider one it holds, or on their encodings by helpers where none it holds admits them |
| [`helper`](helper.md) | helpers for division, multiplication, float remainders, conversion and bulk memory: what no instruction of the target does is a call of a helper mirl delivers, and what one does with an operand the ir's operation traps on is given the test of that trap |
| [`leaves`](leaves.md) | the scalar leaves of an aggregate, which a value of it is built from with `insert` and taken apart into with `extract`, so it crosses a call boundary with no memory between |
| [`masked`](masked.md) | masks meeting memory: masked accesses made lane by lane where no vector unit packs them, and a vector of conditions a unit keeps apart loaded and stored as its bytes |
| [`members`](members.md) | the members of an aggregate and the bytes they hold, the one statement of what a value's padding is, for every legalisation that takes a value through memory or through registers |
| [`merges`](merges.md) | pointers and handles merged where paths join taken out, as spir-v's logical addressing without VariablePointers chooses no pointer at run time and spir-v chooses no image or sampler at any |
| [`multiply`](multiply.md) | multiply forms: the high half of a product the target has no form for is built from the multiplies it has |
| [`narrow`](narrow.md) | narrow integer arithmetic widened to the widths a target computes at |
| [`pool`](pool.md) | constants a target loads from read-only data in place of making them |
| [`publics`](publics.md) | the public byte ranges of a value of `size` bytes held in memory, as a slot's statement (`Metadata.publics`) states them: ascending, none empty, overlapping or touching another, none where every byte is secret |
| [`recast`](recast.md) | reinterpretations through a float of a format the build holds no unit for |
| [`rotate`](rotate.md) | rotates the target does not run natively, made two shifts and an or |
| [`runtime`](runtime.md) | the runtime symbols a target's lowered code names that no source declares: the thread-local lookup function and index cell, the stack probe routine and the routine returns leave through |
| [`shift`](shift.md) | shift bounding: a shift whose count the hardware reduces is given a count below the width, and marked so selection emits the plain instruction |
| [`slots`](slots.md) | slots of a pointer type taken out of memory where the build carries no variable pointer, as spir-v's logical addressing without VariablePointers holds no pointer in a Function variable |
| [`specialize`](specialize.md) | specialization constants made their defaults where no consumer sets them |
| [`split`](split.md) | the walk of a function that splits its values |
| [`swaps`](swaps.md) | atomics of two words made compare and exchange loops |
| [`threadless`](threadless.md) | thread-local globals made ordinary where one thread runs, and refused where the target reaches them by an access no selection forms yet or its system keeps no thread-local storage |
| [`timing`](timing.md) | the timing mode a constant-time function switches on around its own code |
| [`truncation`](truncation.md) | float truncation: a conversion of a float to an integer on a target whose conversion does not saturate is handed only a value within the integer's bounds, and the bound or zero is chosen for every other |
| [`unaligned`](unaligned.md) | accesses below their type's alignment made of accesses the alignment admits |
| [`unscoped`](unscoped.md) | the markers of where a slot's storage begins and ends erased, for a family whose frames give every slot storage of its own |
| [`vector`](vector.md) | vectors legalised to what the target holds: split into the pieces its units hold, and taken lane by lane where no unit computes an operation |
| [`wide`](wide.md) | wide integers split into words of the widest width the target computes at |

| Directory | |
| :--- | :--- |
| [`abi/`](abi/README.md) | calls, entries and returns lowered to the pieces the calling convention places them in |
| [`helper/`](helper/README.md) | helpers for division, multiplication, float remainders, conversion and bulk memory: what no instruction of the target does is a call of a helper mirl delivers, and what one does with an operand the ir's operation traps on is given the test of that trap |
| [`vector/`](vector/README.md) | vectors legalised to what the target holds: split into the pieces its units hold, and taken lane by lane where no unit computes an operation |
| [`wide/`](wide/README.md) | wide integers split into words of the widest width the target computes at |

