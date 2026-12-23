[mirl](../README.md) / [opt](README.md) / **logic**

# mirl.opt.logic

three-input logic: a tree of and, or, xor and not over at most three distinct values becomes one `logic` whose
truth immediate is the tree's truth table, where a vector unit the function's code meets packs `logic` at the
tree's type

a tree is rooted at an and, or, xor or not of a vector of integers, open to a rewrite (`mirl.opt.truth.open`). an
inner node is another such instruction of the root's block and type whose result has exactly one use, an operand
of its parent, so taking the tree into one instruction computes each inner value once and nothing else reads it.
a node read by more than one operand stays a leaf, and stands as the root of its own tree.

a tree splits into cells, each one `logic` over at most three distinct leaves, and a leaf of a cell that is an inner
node is the root of the cell below it. the split is the one of fewest instructions, by dynamic programming over the
trees: the cost of a node is one instruction for the cell rooted at it and the costs of the inner nodes that are
leaves of that cell, the least of these over every cell rooted at the node. a cell has at most `MOST_NODES` nodes.
a cell of one node stays the opcode it is, since `logic` saves nothing over it.

the truth table is the cell evaluated over the bytes 0xf0, 0xcc and 0xaa standing for its first, second and third
leaf, in the order the tree reads them from the left: bit `4a + 2b + c` of the byte the cell gives is the cell's
value at leaf bits a, b and c, as `logic` reads its immediate. a cell of fewer than three leaves reads its first leaf
again in the places it has none, which its table does not depend on.

the rewrite adds no branch and no memory access, keeps the type and the secrecy of the root and reads only what
the tree read, so it keeps constant time. the inner nodes it leaves unread are dead code removal's.

Source: [`src/opt/logic.mach`](../../../src/opt/logic.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Cell`](#cell) | `rec` | a cell: the nodes it takes into one `logic`, its root first, and the distinct leaves it reads |

| Functions | |
| :--- | :--- |
| [`table_of`](#table_of) | the truth table a cell computes: the byte its root gives with each leaf standing for its pattern |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `LOGIC` | `Pass` | `Pass{...}` | the pass: it puts a `logic` in the slot of each tree's root and never touches an edge or a block |
| `MOST_NODES` | `u32` | `8` | the most nodes a cell has, and the most leaves |
| `MOST_LEAVES` | `u32` | `3` |  |
| `PATTERNS` | `[3]u8` | `[3]u8{...}` | the byte standing for each leaf in a truth table: bit k of leaf i's byte is bit `2 - i` of k, so bit k of the byte a cell gives is its value where its leaves hold the bits k spells, the first leaf's highest |

## Types

### Cell

```mach
pub rec Cell {
    nodes:  [8]Instruction;
    count:  u32;
    leaves: [3]Value;
    below:  [3]Instruction;
    reads:  u32;
}
```

a cell: the nodes it takes into one `logic`, its root first, and the distinct leaves it reads

| Field | Type | |
| :--- | :--- | :--- |
| `nodes` | `[8]Instruction` | the nodes, the first `count` |
| `count` | `u32` | how many nodes |
| `leaves` | `[3]Value` | the leaves, the first `reads` |
| `below` | `[3]Instruction` | for each leaf, the inner node it is the result of, the root of the cell below, or `NO_INSTRUCTION` |
| `reads` | `u32` | how many leaves |

## Functions

### table_of

```mach
pub fun table_of(b: *Body, c: *Cell) u8
```

the truth table a cell computes: the byte its root gives with each leaf standing for its pattern

