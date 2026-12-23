[mirl](../README.md) / [legal](README.md) / **address**

# mirl.legal.address

typed address folding: an address a row forms from the type it walks
becomes the byte offset the target's data layout gives, added to the
address it starts at

a row that forms the address of a member states the structure and the
member, and its offset is the member's offset in the data layout. a row
that forms the address of an element states the array, and its offset is
the index read as signed at the pointer's width times the array's stride,
one constant where the index is one. each is laid out by the rules of the
space of the address it takes. every offset is an integer as wide as the
pointer, and the address is a `ptr.add` of it in the slot of the row it
replaces. a member of a member, or an element at a constant index, is one
add from the address the outer one starts at, their offsets summed, so a
nested field costs what a field does. an offset of zero is no add: the
address is the one it starts at, where it has the same type. the pass applies where the target's
addressing is physical, and a target whose addressing is logical keeps the
typed forms, which reach memory through access chains.

the constant of an offset index joins the sum too (`folded`), which leaves an
address the program never forms, and one that may lie outside the address
space: `a + i` where only `a + i + k` is an element. where an access adds a
displacement without wrapping (`Displacement.exact`), as wasm's memarg, the
access would fault there, so the constant is taken out only where the range of
the index (`mirl.pass.analysis.range`) puts that address in the space.

an address read or formed as a number, by `ptrtoint` or `inttoptr`, is put at the width of its pointer: an integer
of another width is zero-extended or truncated to it, as the ir states, so a target selects each at the pointer's
width alone.

a byte count of a `ptr.add` is read as signed at its own width, and a length of a `mem.copy` or `mem.fill` as unsigned
at its own, so each of another width than the pointer's is put at the pointer's width here too: a count sign-extended
or truncated, a length zero-extended. every pass after this one reads both as words of the pointer's width and no
register's upper bits are read as part of a narrower one. a length wider than the pointer is left as it is, since its
bytes past the address space are refused or trapped on where wide integers are legalised (`mirl.legal.wide`), never
cut off.

the folding is an extension or truncation, a multiply and an add, with no
branch and no memory access, so it keeps constant time. a result keeps its
secrecy by the secrecy of the instructions it is made of.

Source: [`src/legal/address.mach`](../../../src/legal/address.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ADDRESS` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the typed addresses it folds and never touches an edge or a block |

