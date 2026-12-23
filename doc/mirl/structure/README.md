[mirl](../README.md) / **structure**

# mirl.structure

| Module | |
| :--- | :--- |
| [`pass`](pass.md) | the structurizer as a legalisation: it runs where the target declares that control flow must be structured, and rewrites any graph until its shape is |
| [`region`](region.md) | the structure of a function: a tree of regions over its blocks |
| [`repair`](repair.md) | threading values to the uses a rewrite of the graph left them not dominating |
| [`rewrite`](rewrite.md) | the rewrites that mend each flaw of a graph's shape |
| [`shape`](shape.md) | the shape of a structured graph: its tree of regions, or the first flaw that keeps it from having one, with each flaw past it that mending it leaves as it is |
| [`subtrees`](subtrees.md) | the dominator tree laid out in preorder, where a subtree is one run of blocks, so a structurizing search gives a whole subtree to a region and reads where its edges lead without visiting its blocks |

