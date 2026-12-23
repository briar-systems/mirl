[mirl](../README.md) / [legal](README.md) / **shift**

# mirl.legal.shift

shift bounding: a shift whose count the hardware reduces is given a count
below the width, and marked so selection emits the plain instruction

the ir gives a shift by the width or more one meaning on every target: zero,
or the sign fill of an arithmetic right shift. a target whose shift takes the
count modulo the width, or leaves it undefined, would give another, so the
pass saturates the count in the ir. a count the range analysis proves below
the width keeps the bare shift. any other count is bounded around a mask that
is all ones exactly when it is in range: a shift that fills with zero is
taken by the count masked to the width and the mask, and an arithmetic right
shift is taken by the count with every bit set when it is out of range, masked
to the width, which fills with the sign. the widths are powers of two, so
the mask to the width is the width less one. a vector shift is left as it
stands: the vector legalisation keeps one only where a unit's row states it,
and a row states the ir's operation, a count at or past the width included,
so its rule saturates the count itself, and it takes any other lane by lane
into the scalar shifts this pass bounds.

the mark says the shift's count is below its width. it is recomputed from
scratch on every run: a shift the analysis cannot prove is rebuilt around a
count it can, so the mark never outlives its proof. a family runs it ahead
of the optimisations of legal ir, so they fold, share and take out the
bounds it makes, and again after them, which marks the shifts they made and
rebuilds any whose count they left unproven. the pass applies where
the target's shifts wrap or are undefined and changes nothing where they
saturate as the ir does.

the bounding is a compare, an extension, a negation, an and, an or and the
shift, with no branch and no memory access, so it keeps constant time. a
result keeps its secrecy by the secrecy of the instructions it is made of.

Source: [`src/legal/shift.mach`](../../../src/legal/shift.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SHIFT_BOUND` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the shifts it rebuilds and never touches an edge or a block |

