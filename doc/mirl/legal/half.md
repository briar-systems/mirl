[mirl](../README.md) / [legal](README.md) / **half**

# mirl.legal.half

formats the build holds no unit for, computed in a wider one it holds, or on
their encodings by helpers where none it holds admits them

a value of a format the target computes in under no condition the build
meets, binary16 and bfloat16 on every register target among them, is held as the integer
of its width that is its encoding, and every operation on it widens each
operand exactly to a wider format the build holds, computes there once and
narrows the result once, rounding to nearest with ties to even. the wide
format is read from the number format table and the target's held rows,
never a format's name, as the narrowest held one the rule of the operation
admits, which `mirl.target.basis.through` states and argues:

- add, subtract, multiply, divide, square root, remainder, the minimum and
  maximum and the integral roundings compute in binary32 for binary16 and
  bfloat16, whose results it rounds as one rounding does, and a remainder, a
  minimum, a maximum and an integral rounding are exact there.
- a fused multiply-add computes in binary64 for binary16. bfloat16 has the
  range of binary32, over which its addend may be too far below the product for
  any held format to tell the sum from a tie, so no format computes it and a
  helper does.
- a comparison compares the widened values, which is exact.
- a sign operation computes in no format. it is integer code on the
  encoding, which keeps every other bit.
- a conversion to an integer converts the widened value, which is the same
  value. a conversion from an integer converts to the wide format and narrows,
  after the integer is made one the wide format holds and the narrow one rounds
  alike (`trimmed`), where it holds not all and one past it is no infinity of the
  narrow format. on lanes either may go through integers as wide as the wide
  format (`mirl.target.lowered.integer_bits`).
- a conversion to another format widens, then converts from the wide format
  natively, which is exact, or is the one instruction the target states
  between the two. a conversion from another format narrows from its
  own encoding, one rounding.

a format the build holds is computed in as it is but for one thing: a
conversion to one whose row states its conversions computed
(`mirl.target.capability.Rounds`) narrows from the other format's encoding
as well, since the consumer would choose the direction it rounds in.

where the target's row of the format states an instruction that converts it
to or from a format the build holds, as x86-64's f16c does binary16 to and from
binary32 and aarch64's bfcvt narrows binary32 to bfloat16, a widening or a
narrowing between the two is that conversion of
the format, a reinterpretation of the encoding, and a widening to a format
past it widens that one again, which is exact. a narrowing from a format past
it is not taken through it, as two roundings are not one. the instruction
quiets a nan, so it widens no operand of an operation of several whose format
gives a signalling nan before a quiet one. `mirl.target.lowered` decides which
conversions are instructions, and answers a pass that packs an operation on a
vector of the format ahead of this one.

every other widening and narrowing is integer code on the encodings: sign,
exponent and significand are taken apart and put together. between two formats
of one exponent field, as bfloat16 and binary32, the encoding is a prefix of the
other's, so one is a shift and the other one rounding of the whole. elsewhere a narrow
subnormal is widened as the exact product of its significand and the least
subnormal's power of two, the wide format's subnormals narrowed by adding the
power of two whose unit is the narrow least subnormal and taking it away
again, which the wide addition rounds to nearest even, after an integral
rounding to nearest even has made that addition exact where the wide format's
additions round otherwise, and the normal range
rounded to nearest even on the integer, its carry moving into the exponent.
a wide format twice the width of the basic one, where its operations do not round
to nearest even, is first taken to the basic one's encoding, on its two words
alone, so the build need hold no integer of its width.
a value at or past the narrow overflow threshold narrows to the infinity of
its sign. a nan operand widens keeping its sign, payload and signalling bit,
so the wide unit chooses and quiets it as the target would, and a nan
narrows as the target's row of the lowered format states, see
`mirl.target.capability.Lowered`: kept, its sign and the top of its payload
quieted, so the wide format's rule carries through, or the canonical nan. a
nan a conversion gives follows the nan rule of the other format's held row:
the canonical nan where the row states it, and the nan quieted otherwise,
and a narrowing that makes every nan the canonical one makes that one too.

the value is kept as the format at the function's boundaries, its entry, a
call's arguments and results and a return, where the convention's half
precision rule places it, each read and made by a reinterpretation of its
encoding, a constant there too. every other value of the format becomes its encoding: a load or
store accesses the integer, a select chooses it and a block parameter holds
it. where the target's row of the format keeps it as its encoding, as
spir-v's binary16 without Float16, whose OpTypeFloat 16 is no value there,
the boundaries and the stack slots hold the encoding too: the function's
signature, its parameters, a call's arguments, results and signature, a
returned value, a slot and a constant left there are retyped as the
encoding, so the format is left only in memory. a vector of the format a
unit holds whole is computed the same way at its width, lane for lane: its
widening, operation and narrowing are vector operations, each of which the
unit must compute over packed lanes, its constants are the vectors of their
lanes' encodings, and its splats, builds, shuffles, extracts and inserts
move encodings. a vector no unit holds is left, and none reaches a register
target, whose vector legalisation takes it lane by lane first.

an operation no held format admits, on a soft float build every operation of
binary32 and binary64, is a call of a soft helper of mirl.legal.helper.table
on the encodings of its operands, delivered into the module before the
function is rewritten: an arithmetic operation, a minimum or maximum, an
integral rounding and a remainder of its format, a comparison as the mask
the helper gives tested against the relation and order of the opcode's row,
a conversion to or from an integer of its width, and a conversion between
two formats where either is computed by helpers alone or both are computed
elsewhere. every nan a helper gives follows the rule the target's row of the
format states for its helpers, which the delivery fills in.

nothing made branches or reads memory, a select is a mask, and every helper
runs in a time that depends on no value it is given, so the pass keeps
constant time, and every value made reads as the instruction it stands in
for, its secrecy included.

Source: [`src/legal/half.mach`](../../../src/legal/half.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HALF` | `Pass` | `Pass{...}` | the pass: it adds instructions and block parameters and never touches an edge's target or a block |

