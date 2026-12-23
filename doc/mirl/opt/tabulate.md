[mirl](../README.md) / [opt](README.md) / **tabulate**

# mirl.opt.tabulate

tables of constants: a multi-way branch or a chain of tests whose every arm only hands one block constants becomes a
load of the constants from a read-only table

the branch is a `switch`, or a chain of tests of one value against constants as switch recognition reads one
(`mirl.opt.switch`). an edge of it is followed through each block that takes no parameter and holds nothing but a
`br`. where every case's edge reaches one block, each argument it passes there is one value on every such edge, or an
integer constant of at most 64 bits on each. an argument of the second kind is a column of the table: an array of one
entry for each value from the least case to the greatest, of the narrowest integer of 8, 16, 32 or 64 bits that gives
every entry back by a zero or a sign extension. a value between the two that is no case takes what the first edge
hands the block, so a branch with such a gap is taken only where that edge reaches it with arguments of the same kind.

the branch becomes a test of the value less the least case, unsigned, against the number of entries, taken to a new
block that loads each column's entry at it and goes on to the block the arms reached, and otherwise the first edge as
it was. so the first edge may do anything where there is no gap. the load stands behind the test, so it never reads
past the table. the blocks only the branch entered are erased. a value passed unchanged was defined above the branch,
as the blocks it was followed through define nothing.

the rule by which a branch is left alone: the target makes no table of a branch of its cases (`mirl.legal.chain`,
`admitted`), whose density the table of constants is held to as well, no column holds two values over the cases, which
is one test of the range or of a mask, or more than `COLUMNS` do. a chain is read from its first test as far as the
arms agree, and again from the test after.

a table is a constant of its module alone, named for its entries, so two branches of the same constants read one.

it runs ahead of if-conversion, which would make selects of the last arms of a chain. it costs each block that ends in
a branch the edges of the chain or the `switch` it starts and its cases sorted. it reads memory at an address made
from the value branched on, so it breaks constant time and every function that requires it is skipped.

Source: [`src/opt/tabulate.mach`](../../../src/opt/tabulate.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TABULATE` | `Pass` | `Pass{...}` | the pass: it adds a block and removes blocks and edges, and adds constants to the module |

