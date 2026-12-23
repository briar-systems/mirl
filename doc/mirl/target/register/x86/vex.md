[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **vex**

# mirl.target.register.x86.vex

the x86-64 encodings: each sse row in its vex form, which a build with avx writes in its place

vex encodes every sse instruction of xmm registers and memory, reading its
first source apart from its destination where sse reads and writes one
register, so an sse row that ties its first operand is written as the vex
row of that operand written and read and the rest as they stand, and every
other row operand for operand. each vex row writes the bits of the ymm
register above its xmm destination zero where sse keeps them, which no value
held in the xmm register reads (`mirl.machine.function.virtual`), so a build
with avx runs no instruction of legacy encoding beside vex ones and pays no
transition between them. sse rows no vex row encodes, sha's, the variable
blends that read xmm0 and mmx's, stay as they are, and the cleaning stage
cleans the state before them (`clean.CLEANING`).

where the vex form of a row the doit list names is a row it does not, the
encoding names the vex row of the same effect the list does name, so the
timing a constant-time function was proved under holds: movaps and movups
as vmovdqa and vmovdqu, xorps as vpxor, a load and a store of a single as
vmovd, and the merge of a single into the low lane as vpblendd under avx2,
before vmovss, which the stage passes over in a function that requires
constant time. the encodings are in the order of their sse rows' indices,
each row's in the order they are tried, as the stage reads them.

an sse row names xmm0 to xmm15 alone, and only its vex form has the evex
twin that names xmm16 to xmm31, so a copy or a frame's move, which must name
whichever register the allocation chose, is a vex row where the build holds
avx and an sse row where it does not (`LEGACY`).

Source: [`src/target/register/x86/vex.mach`](../../../../../src/target/register/x86/vex.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HELD` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a vex row requires: a build with avx |
| `LEGACY` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a row of legacy encoding a vex row stands in for requires: a build without avx |
| `REACHES` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what a vex row of 128 or 256 packed bits requires to name every register the build has: avx-512vl, which its evex twin is of, or no avx-512f, which xmm16 to xmm31 are of |
| `WHOLE` | `masc.core.requirement.Requirement` | `requirement.Requirement{...}` | what an evex row of a whole zmm register standing in for one that does not reach requires: avx-512f without avx-512vl |
| `ENCODINGS` | `Encodings` | `Encodings{...}` | the x86-64 encodings |

