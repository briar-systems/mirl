[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / [aarch64](README.md) / **abi**

# mirl.target.register.aarch64.abi

the aarch64 calling conventions: aapcs64, apple's darwinpcs, windows'
aapcs64win and arm64ec

implemented to the procedure call standard for the arm 64-bit architecture,
"parameter passing" (aapcs64 2025q4, stages a to c), to apple's "writing
arm64 code for apple platforms", which darwinpcs states as differences from
it, to microsoft's "overview of arm64 abi conventions", which states
aapcs64win the same way, and to microsoft's "overview of arm64ec abi
conventions", which states arm64ec over both arm64's and x64's. the one
classifier reads every row: the
registers, the word, the pairing and the packing are the row's, and the
unnamed rule is its variadic model, so no row has code of its own.

a value is placed by the first rule that takes it:
- a value the call passes by reference takes a general register or a slot
  for its copy's address
- a float or a short vector of 8 or 16 bytes takes the next vector register
  (c.1), and with none left goes on the stack (c.4 to c.6). a vector of any
  other size is no type either standard states, and travels as the row's
  mirl-defined `defined` row says
- a homogeneous aggregate, of one to four members of one float format or of
  one short vector size, takes as many consecutive vector registers when
  they are all free (c.2), and otherwise none is left (c.3) and it goes on
  the stack whole
- a composite wider than 16 bytes travels by reference (b.4)
- an integer, a pointer or a composite of up to 16 bytes takes one or two
  general registers, starting at an even register when the value's
  alignment is 16 and the row pairs even (c.9 to c.12), as every row but
  darwinpcs does. with too few left, none is left (c.13) and it goes on the
  stack whole
- on the stack a value starts at its alignment, at least 8 where the row
  packs by slot (c.14 to c.17). a composite's size is rounded up to 8 (b.5)
  and it starts at 8 at least under every row, darwinpcs packing at their
  own size a scalar and a homogeneous aggregate, which b.3 leaves unmodified
- the alignment of a composite that states one for itself is its members'
  under aapcs64, whose rule b.6 passes a copy at its natural alignment.
  darwinpcs and aapcs64win state no such copy and read the argument's own
  alignment. a homogeneous aggregate goes on the stack at its members' under
  every row (c.4)
- a short vector's alignment on the stack is its size ("short vectors"), and
  so is that of a homogeneous aggregate of them, whatever the data layout
  aligns one of 8 bytes to
- under darwinpcs an unnamed value goes on the stack in 8 byte slots
- under aapcs64win every argument of a variadic call, named or not, takes
  the words of one area whose first 64 bytes x0 to x7 hold, at its
  alignment, and no vector register
- under arm64ec every argument of a variadic call, named or not, takes one
  word as x64 places it, in x0 to x3 and then in 8 byte stack slots, a
  composite of 1, 2, 4 or 8 bytes in its word and any other composite or
  value wider than a word by reference
results are placed as a first named argument would be, in the result
registers, and a result that would travel by reference makes its address
travel in x8, which is no argument register. a call may be a tail call when
it passes nothing on the stack and no result by reference.

Source: [`src/target/register/aarch64/abi.mach`](../../../../../src/target/register/aarch64/abi.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `AAPCS64` | `Convention` | `Convention{...}` | aapcs64, linux's and freestanding's |
| `DARWINPCS` | `Convention` | `Convention{...}` | darwinpcs, apple's arm64 abi |
| `AAPCS64WIN` | `Convention` | `Convention{...}` | aapcs64win, windows' arm64 abi, which follows aapcs64 for every call but a variadic one (microsoft's arm64 abi, "parameter passing"): x0 to x7 and v0 to v7 pass and return, a wide result's address travels in x8 ("return values"), x19 to x29 and the low 64 bits of v8 to v15 are kept ("integer registers" and "floating-point/simd registers"), and x18 is reserved |
| `ARM64EC` | `Convention` | `Convention{...}` | arm64ec, the arm64 code of an image whose code interoperates with x64's (microsoft's "overview of arm64ec abi conventions") |
| `ARM64EC_X64` | `Convention` | `Convention{...}` | the x64 side of an arm64ec bridge: x64's placement by position in the arm64 registers x64's map to, the callee's address leading in x9 ("entry thunks", "exit thunks") |
| `ARM64EC_NATIVE` | `Convention` | `Convention{...}` | arm64ec with the callee's address leading in x9, which a checked call hands the address the check found and an exit thunk takes it in ("exit thunks") |
| `ARM64EC_CHECK` | `Convention` | `Convention{...}` | the call that checks an indirect callee of arm64ec code before the call itself, through __os_arm64x_check_icall ("calling checkers") |
| `AAPCS64_MACH` | `Convention` | `Convention{...}` | mach's own convention beside aapcs64: x0 to x7 and v0 to v7 pass and return, a result past the spread travels by reference through x8, the callee keeps what aapcs64's does, and a narrow integer is extended |
| `DARWINPCS_MACH` | `Convention` | `Convention{...}` | mach's own convention beside darwinpcs, darwin's frame and reserved x18 |
| `AAPCS64WIN_MACH` | `Convention` | `Convention{...}` | mach's own convention beside aapcs64win, windows' frame and its probe, which changes x16 and x17 alone, and reserved x18 |

