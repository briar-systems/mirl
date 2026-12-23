[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / **x86**

# mirl.target.register.x86

| Module | |
| :--- | :--- |
| [`abi`](abi.md) | the x86-64 calling conventions: system v and windows x64 |
| [`axes`](axes.md) | the x86-64 rows of every axis a target is assembled from |
| [`bound`](bound.md) | the minimums and maximums of the x86-64 table: fmin, fmax, fminnum and fmaxnum of binary32 and binary64, each an sse sequence with no branch |
| [`clean`](clean.md) | the x86-64 cleaning: the upper halves of the vector registers, which vzeroupper clears |
| [`count`](count.md) | the x86-64 vector shifts and rotates by a count of one known integer in every lane, and avx-512's rotates |
| [`evex`](evex.md) | the 512 bit emits of the x86-64 table: avx-512's lanes in a zmm register, in evex form |
| [`f16c`](f16c.md) | binary16 converted to and from binary32 under f16c, for a build that computes binary16 in binary32 (`mirl.legal.half`), and in zmm registers under avx-512f |
| [`fp16`](fp16.md) | binary16 under avx512_fp16: its scalar rules in the xmm registers and the rules of its unit's lanes (`mirl.target.register.x86.axes`) |
| [`frame`](frame.md) | the x86-64 frame code: the instructions of each move the frame makes |
| [`hook`](hook.md) | the x86-64 table's guards and the immediates it computes from constants |
| [`kmask`](kmask.md) | the opmask rules of the x86-64 table: a vector of conditions held in a k register (`rules.HOLDS`) |
| [`lanes`](lanes.md) | the x86-64 lane rules: splat, build, shuffle, extract, insert and the reductions, the guards they read and the immediates they compute |
| [`loop`](loop.md) | the x86-64 loops: the read-modify-writes no locked instruction does, each a compare and swap retried until it stores |
| [`mask`](mask.md) | the masks of a float's sign and of the rest of its bits, which the x86-64 sign rules read from read-only data |
| [`move`](move.md) | the x86-64 moves: the value of one register into another of its class, and the exchange of two |
| [`narrow`](narrow.md) | the narrowing of a vector's lanes on x86-64, which keeps the low bits of every integer lane and rounds a binary64 one to binary32, in the rounding mode, by cvtpd2ps alone |
| [`routine`](routine.md) | the routines x86-64's declarations name, written in its own instructions |
| [`rules`](rules.md) | the x86-64 selection table: rules, constants and the classes that hold values |
| [`short`](short.md) | the x86-64 rows written in a short form once their registers are allocated |
| [`sse`](sse.md) | the sse2 to sse4.2 sequences of the x86-64 table that the admission rule gains: rows with no one instruction, each correct for every input and made of instructions whose timing reads no lane's value |
| [`vex`](vex.md) | the x86-64 encodings: each sse row in its vex form, which a build with avx writes in its place |
| [`wide`](wide.md) | the 256 bit emits of the x86-64 table: avx2's integer lanes and avx's float lanes in a ymm register |

