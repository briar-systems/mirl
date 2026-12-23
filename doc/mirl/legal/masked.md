[mirl](../README.md) / [legal](README.md) / **masked**

# mirl.legal.masked

masks meeting memory: masked accesses made lane by lane where no vector unit packs them, and a vector of conditions
a unit keeps apart loaded and stored as its bytes

a `load.masked` or `store.masked` stays where a vector unit the function's code meets holds its vector and its mask
whole in one piece and a row of the unit states the opcode at the lane type, which selection then takes as one
instruction. every other one is made lane by lane: each lane's condition is extracted and branched on, and only an
active lane's `load` or `store` runs, at the address plus the lane's offset, so no inactive lane is accessed and none
can fault. a load's inactive lanes are its passthrough's, its result built of the lanes each join gives.

a vector of conditions lies in memory one byte a lane, 0 or 1, and a unit that keeps its masks in a register file of
their own (`capability.MaskPlace.file`) holds one a bit a lane, which no load or store of the file's registers
reads or writes as those bytes. so where the function's code splits such a vector to such a unit, a `load` of it is
a load of the vector of bytes it lies as and the comparison of those bytes with zero, and a `store` of it is the
store of its zero extension to those bytes, each as the access it stands for. the pass runs ahead of the vector
legalisation, which splits the lanes, conditions and builds it leaves.

Source: [`src/legal/masked.mach`](../../../src/legal/masked.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `MASKED` | `Pass` | `Pass{...}` | the pass that rewrites a masked access, or one of a vector of conditions, its target has no instruction for |

