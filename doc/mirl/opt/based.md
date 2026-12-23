[mirl](../README.md) / [opt](README.md) / **based**

# mirl.opt.based

an address computed as an integer formed again as a step from a base

a front end that computes on addresses as integers reads memory through an
`inttoptr` of a sum. selection names a base, an index and a displacement in
an access's memory operand from the steps of a `ptr.add` alone, so the sum
would be formed in a register ahead of every access. this pass makes the
`inttoptr` of a sum a `ptr.add` of one of its operands and the `inttoptr` of
the other, and that one again where it is a sum itself, so selection folds
it as it folds any other address.

the operand that becomes the base is the one selection can only name as a
register: the other is a constant, or a shift or a product by one, which an
access names as its displacement or its scaled index. the base is no object:
it is the `inttoptr` of an integer, which is all any reader of an address
finds at the end of its steps (`mirl.target.steps`), as it found the
`inttoptr` of the sum before, so the choice of the operand claims nothing of
which object the address reaches.

a sum some instruction reads as an integer is computed whether the address
is a step or not, so it stays. the target must add an access's displacement
modulo the address's width, as the integer sum wraps
(`Capabilities.displacement`), and the address legalisation has put every
`inttoptr` at the width of its pointer. a family runs the pass past its last
common subexpression elimination, which has merged equal sums, and ahead of
the sinking of constant steps (`mirl.opt.sink`), which takes the steps it
makes to the accesses of other blocks.

the pass makes one addition of another and adds no branch, access or edge,
so it keeps constant time.

Source: [`src/opt/based.mach`](../../../src/opt/based.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BASED` | `Pass` | `Pass{...}` | the pass: it rewrites instructions in place, never an edge |

