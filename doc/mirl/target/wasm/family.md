[mirl](../../README.md) / [target](../README.md) / [wasm](README.md) / **family**

# mirl.target.wasm.family

the webassembly family: the targets whose values live in the locals of a
function, whose control is structured, whose addresses are physical and
which evaluate on an operand stack

its build is masc's wasm set with the target's baseline and the extensions a
build adds, its one convention row the basic c abi resolved with no register
file, and its back end mirl.target.wasm.module, which makes one relocatable
wasm object, of which mink's link makes the final module where the build's
options ask for it. its rows are the register family's that apply to it, in
their order but for one pair, after the thread-local variables a target with
one thread reaches as ordinary ones are made so: aggregate values taken apart,
vectors split to what the build holds, binary16 computed in binary32, helpers,
the bounding of a conversion of a float to an integer the target's conversion
does not saturate, the abi's pieces, the aggregates and vectors they place
taken apart, the slots those leave loaded and stored leaf by leaf split and
promoted, the stores left of a member and of the padding zeroed beside it
joined, the reinterpretations through binary16 they make taken out, and the
binary16 values passed by reference made encodings, the float stand ins,
narrow arithmetic widened and wide integers split, in the other order from the
register family's, as the conditions the splitting joins are held as an i32's
0 or 1, on which i32.and, i32.or and i32.xor are exact, so none of them needs
widening, the multiply forms and shift bounding, the neutral optimisations of
legal ir with dead code removal, the constant pool and the shift bounding
again, then the markers of where a slot's storage begins and ends erased, as
no two slots share storage here, after every row that may make one (the
aggregates legalisation marks the slots of large values), the stale rule's row
(`mirl.ct.fresh`), and the structurizer last, so the region tree the emitter
reads is the graph as it is and neither meets a marker. the stale rule judges
the body ahead of the structurizer, which keeps every frame access along every
path a run takes, since the paths a dispatch adds are paths no run takes,
which the rule must not judge.

Source: [`src/target/wasm/family.mach`](../../../../src/target/wasm/family.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FAMILY` | `Family` | `Family{...}` |  |

