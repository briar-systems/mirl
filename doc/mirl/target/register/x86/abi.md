[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [x86](README.md) / **abi**

# mirl.target.register.x86.abi

the x86-64 calling conventions: system v and windows x64

sysv64 is implemented to the system v x86-64 psabi, 3.2.3 "parameter
passing", and win64 to microsoft's "x64 calling convention". each row's
classifier reads its registers from the row it is called through, and a
value neither states a passing for travels as the row's mirl-defined
`defined` row says.

sysv64 classifies a value by eightbytes: each takes the merged class of what
lies in it, INTEGER, SSE, SSEUP, X87, X87UP or MEMORY, and a value wider than
eight eightbytes, one wider than two that is not one SSE and SSEUP after it,
one with a member off its alignment or one any eightbyte of which is MEMORY
travels in memory. an INTEGER eightbyte takes the next integer register and
an SSE one the next vector register, the SSEUP after it joining it there,
seen as its ymm or zmm where they fill 32 or 64 bytes. a value whose
eightbytes find too few registers of either class free travels whole on the
stack and takes none, as an unnamed one of more than two eightbytes always
does (3.5.7). an __m256 or an __m512 on the stack starts at a multiple of its
size on every build, in an area aligned to it (3.2.2). an X87 value
travels on the stack as an argument, and as a result is refused, since the
selection holds no x87 register. a result in memory travels by reference to
a copy whose address is an implicit first argument, and the callee hands it
back in rax. a variadic caller sets al to how many vector registers carry
arguments, written as the whole of rax as any narrow argument is written as
the whole of its register.

win64 gives each argument one eight byte slot by position: the first four
take rcx, rdx, r8 and r9 or xmm0 to xmm3 by their position, the rest the
stack at eight bytes per position, over the 32 bytes of home space the
caller reserves. a float takes the vector register of its position and, when
unnamed, the integer register too. a value of 1, 2, 4 or 8 bytes that is no
float, an __m64 and a vector of 2 or 4 bytes among them, takes the integer
register, and every other value, an __m128, an __m256, an __m512 and a
128-bit integer among them, travels by reference to a copy. a result of 1,
2, 4 or 8 bytes comes back in rax, a float, an __m128 and a 128-bit integer
in xmm0, the integer's low half in the low 64 bits, an __m256 in ymm0 on a
build with avx and an __m512 in zmm0 on one with avx-512f, the registers
whose low part is the xmm0 the abi returns a vector type in, naming only the
16-byte ones, and any other result by reference to a copy whose address is an
implicit first argument, handed back in rax. microsoft's abi states nothing
of a 128-bit integer, whose passing is mirl's own. the default convention
passes no vector in a register, which only __vectorcall, a convention a
declaration opts into, does.

a vector is __m64 or __m128 under sysv64, of 8 or 16 bytes, of 32 bytes
an __m256 on a build with avx and of 64 bytes an __m512 on one with
avx-512f, of any lanes, which travel whole in the next vector register's ymm
or zmm and return in ymm0 or zmm0: the register only carries the value, so
a build whose units compute its lanes in narrower pieces moves it between
the register and those pieces (`mirl.legal.abi`). without the register the
psabi classes it MEMORY. under win64 it
is also one of 2 or 4 bytes, which travels as the integer of its bytes does,
and an __m256 or __m512 travels by reference as an argument and returns in
ymm0 or zmm0 where the build has the register (the row's `runs`), and
through the implicit first argument where it has not.
what neither specification states each row defines in its `defined` row: a
vector of another size, which under sysv64 is classed by its lanes where it
has 1, 2 or 4 bytes, under win64 an integer wider than 128 bits and a
16-bit float. the bits of a register or a slot past a value's
memory representation are unspecified under sysv64 and undefined under
win64, so neither row reads them of a narrow integer it receives, and a
condition is its byte of 0 or 1. filling them is a caller's to do, so
under sysv64 an argument of a signature that states an extension is extended
as it states, which a foreign callee may be compiled to read.

Source: [`src/target/register/x86/abi.mach`](../../../../../src/target/register/x86/abi.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIN_DEFINED` | `Defined` | `Defined{...}` | mirl-defined, no spec states this: a vector of another size than 2, 4, 8, 16, 32 or 64 bytes, an integer wider than 128 bits or a 16-bit float |
| `WIN_CLASSIFIERS` | `Classifiers` | `Classifiers{...}` | windows x64's placement, which reads its registers from the row it is called through, so arm64ec's row of the x64 side places by it in the arm64 registers x64's map to |
| `SYSV64` | `Convention` | `Convention{...}` | system v x86-64 |
| `WIN64` | `Convention` | `Convention{...}` | windows x64 |
| `SYSV64_MACH` | `Convention` | `Convention{...}` | mach's own convention beside system v x86-64, on linux and darwin |
| `WIN64_MACH` | `Convention` | `Convention{...}` | mach's own convention beside windows x64 |

