[mirl](../README.md) / [opt](README.md) / **cse**

# mirl.opt.cse

common subexpression elimination: a computation that repeats an earlier one
is replaced by the earlier result

the blocks are walked down the dominator tree, so an earlier instruction
always dominates the later one it stands for. two instructions are the same
computation when they have the same opcode, flags, secrecy, result types,
immediates and operands, an operand being the same value or a constant of
the same bits, so distinct zeros and nan payloads stay apart. a commutative
operation, as the algebra table states it, matches with its operands
swapped. they are found through a table keyed by that identity, scoped to the
tree, never by comparing pairs.

a row that states itself mergeable is a candidate, and so is a call that reaches no memory beyond its callee's frame
(`mirl.opt.instance.pure_call`), whose results its arguments alone decide. a row that reads memory,
writes none and states no memory ordering is a candidate too, and its
instance stands for an earlier one only while nothing between them may write
what it reads. the memory analysis states what each instruction may touch.
the loads still available are indexed by the group of the place they read,
so a write is asked of the loads of its own group alone. it ends those whose
place has no group by the kind of base they have (`memory.classes_alias`), and
an ordered access or a write whose place has no group ends the availability of
every load. a write that may reach anywhere, as a call, ends every load but those
of a slot whose address never escapes, which it cannot reach. a load of bytes nothing writes during the call
(`mirl.pass.analysis.memory.fixed_read`) is a computation of its address alone, as one that touches no memory, so
nothing ends it. only a scalar is taken so: an aggregate is moved from memory to memory by the store that reads it
(`mirl.legal.aggregate`), and one read by two stores apart would be held in registers between them. a block with
more than one way in keeps
the loads available at the end of its immediate dominator less those any block on a path between the two
may change: every block that reaches it without passing the dominator, found backward from its ways in, has
each of its accesses end loads as if it ran there, a loop's own body among them where a back edge enters. a
region of more than REGION blocks, or a block no path from the entry reaches, ends every load instead. a volatile
or ordered access, and a kept write, are never merged, and a write that is
kept ends availability as any other.

a merge can leave an operation reading the survivor for both of its operands, as `eq(x, x)` of two loads of one
place, and a compare or a two-way branch that reads the survivor stands under the tests of it that came before, as the
second of two tests of one loaded value, neither of which algebraic simplification, which ran before, could see. once
the walk ends the pass hands those operations, and nothing else, to algebraic simplification
(`mirl.opt.algebraic.settle`), so the settling costs nothing where no merge made one.

the survivor keeps its own metadata. both of two merged instructions are
equal in secrecy, so no public use comes to read a secret value, and the
body edits refuse the rest. the pass adds no branch and reads no secret, so
it keeps constant time.

Source: [`src/opt/cse.mach`](../../../src/opt/cse.mach)

| Functions | |
| :--- | :--- |
| [`same_immediate`](#same_immediate) | whether two immediates are the same |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CSE` | `Pass` | `Pass{...}` | the pass: it removes instructions and values |

## Functions

### same_immediate

```mach
pub fun same_immediate(x: Immediate, y: Immediate) bool
```

whether two immediates are the same

