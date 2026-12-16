# Carries of sums

the `overflow` pass (`mirl.opt.overflow`) reads an unsigned compare of a sum against one of its own operands as the
carry out of that sum: `lt.u(add(a, b), a)` and `lt.u(add(a, b), b)` hold exactly where the exact sum of `a` and `b`
does not fit the type, which is the second result of `add.ov.u(a, b)`. a `>` spelling, `a > a + b`, is the same
`lt.u` with its operands taken the other way round, so it is one case. the add becomes one `add.ov.u` in its place,
whose first result takes every use of the sum, and the compare's uses take its second. a second compare of the same
sum against either operand reads the carry the first one made, so one sum gives one carry however often it is tested.
`s + c` with `c` the zero extension of a carry, compared against `s`, is the same form, so a chain of limb adds
written with compares is a chain of carried adds.

it takes a scalar integer of at least a byte and at most the widest the target's arithmetic holds
(`mirl.target.capability.widest`), where every target selects `add.ov.u` as it stands or through the narrow integer
legalisation: x86-64 as `add` and `setb`, aarch64 as `adds` and `cset`, risc-v as `add` and `sltu`, and wasm and
spir-v from their own rows. a wider integer keeps the compare, which the wide integer legalisation splits into the
carried adds of its words anyway. it never rewrites a volatile instruction, nor a compare whose result is secret
where the sum is not, or the other way round, so every value keeps the secrecy it had. the carried add is computed
with no branch and no memory access, so a function that requires constant time keeps its guarantee.

it runs late among the optimisations of open ir, after vectorisation and contraction, so a loop the vectoriser reads
still holds the add and compare it packs, and before dead code removal.

a carry in read through `adc` is not formed: the carry is an `i1` value between selected instructions, and x86-64's
flags are no register class, so a rule cannot hand the flag one carried add sets to the next. `adc` of a carry held in
a register costs as many instructions as the add of its zero extension.
