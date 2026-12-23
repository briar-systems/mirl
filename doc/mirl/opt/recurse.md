[mirl](../README.md) / [opt](README.md) / **recurse**

# mirl.opt.recurse

recursion of a function into itself: its direct calls of itself become jumps where they are its last act, and are
expanded into it a bounded number of levels where they stay calls

a self call is a direct call of the function it stands in (`mirl.pass.analysis.calls.direct`, so never one through
a pointer and never of a definition another may replace at link time), not kept or volatile, with one argument per
entry parameter of the parameter's type and secret only where the parameter is. calls between two or more functions
are not self calls, so a mutual recursion is left as it is. the function keeps its one body and its one symbol, so
its address and identity are what they were.

a self call is in tail position where the instruction after it ends its block by returning its results: a `ret` of
them in order, or a `br` passing them to a block that holds nothing but a `ret` of its parameters in order, the one
exit a front end's returns share. it accumulates where one combining instruction stands between the two: the call's
one result, used by nothing else, combined with another value `a` by an operation of `COMBINES`, whose one result
the end returns. each of those operations is exact, associative and commutative on an integer of any width, so
`ret a op f(x)` is `acc op a op f(x)` for the accumulator `acc` the caller folds the result into, and every other
`ret v` is `ret acc op v`. a float operation is never one, nor is any operation on a vector or a secret value.

where a function has a tail or accumulating self call, its entry block is split ahead of its first instruction into
a header taking the entry's parameters, and one more for the accumulator where a call accumulates, which every use
of the entry's parameters reads from then on. the entry branches to the header passing its parameters and the
operation's identity. each tail call and its end become a branch to the header passing the call's arguments and the
accumulator as it was, each accumulating one a branch passing the call's arguments and `acc op a`, and each `ret`
returns `acc op` what it returned. only the operation of the first accumulating call met is taken: a call
accumulating by another stays a call. a function holding a slot (`alloca`) is left alone, as a slot whose address
reaches the call would be shared by the trips the loop makes in place of the frames the calls made.

a self call that stays a call after that is expanded into the function, the copy taking a body as it stands once
the jumps are made, where the function states `never` of neither inlining nor vectorising, which both keep a call
into it a call, holds no inline assembly and measures at most SIZE instructions. a template of the whole body is
copied once, unreached, and each expansion copies the template: the call's block is split after the call into a
block taking its results, the call becomes a branch into the copy's entry passing its arguments, and each `ret` of
the copy a branch to that block passing what it returns. the self calls of each copy are expanded in turn, level by
level in the order they stand, while the body grows by no more than BUDGET instructions and the levels are at most
LEVELS deep, and the template is erased once no more are made.
every copied instruction is inlined through a site naming the call and the function, as the inliner's are
(`mirl.opt.scopes`).

a jump made of a tail call is a back edge of the function's own body, never a jump out of it, so the frame the
function runs in is the frame every trip shares and nothing is asked of the target's calling convention. the frame
a call made is gone from an optimised backtrace, and recursion that would overflow the stack runs in one frame.

it changes how long the code takes, so every function that requires constant time is skipped.

cost: one scan of each function's instructions for a self call, and nothing more for one that makes none. a
function that makes one is scanned again for its sites and its returns, and an expansion copies at most BUDGET
instructions in all.

Source: [`src/opt/recurse.mach`](../../../src/opt/recurse.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `RECURSE` | `Pass` | `Pass{...}` | the pass: it adds blocks and moves edges |
| `SIZE` | `usize` | `32` | the most instructions a function measures for its self calls to be expanded into it |
| `BUDGET` | `usize` | `64` | the most instructions the expansions of one function add in all |
| `LEVELS` | `u32` | `2` | the deepest level a copy is expanded at, the call in the function itself being the first |

