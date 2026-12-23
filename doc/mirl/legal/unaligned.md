[mirl](../README.md) / [legal](README.md) / **unaligned**

# mirl.legal.unaligned

accesses below their type's alignment made of accesses the alignment admits

a load or store states the alignment its address has, which a member of a
packed aggregate, as mach states it, or a piece the abi legalisation reads
or writes at an offset of one, puts below the alignment the data layout
gives its type. a target whose row says it carries
out no such access (`Target.misaligned`) may trap on one, so the pass makes
each of them of accesses of integers, each the widest power of two at most
the word that the alignment at its offset admits and the bytes left hold,
the rule copies of a known length follow (mirl.transform.moves). a load joins
its pieces into the integer of the type's size, each extended and shifted to
its place by the target's byte order, and a store takes each piece out of
that integer. a float or a vector is that integer reinterpreted and a
pointer that integer converted. every piece carries the access's flags, so
a kept store stays kept in each, and the last instruction made stands in the
access's slot.

the pass runs before the wide integer legalisation, which splits an integer
or a float wider than the target computes at into words, and the narrow one,
which widens the arithmetic it makes. nothing made branches or reads a value
to decide anything, and every piece reads as the access it stands in for,
its secrecy included, so the pass keeps constant time.

Source: [`src/legal/unaligned.mach`](../../../src/legal/unaligned.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNALIGNED` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the accesses it splits and never touches an edge or a block |

