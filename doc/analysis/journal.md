# Journal

how the analyses of a function stay true to its body as passes edit it: one
writer, an ordered journal of what each edit changed, and a revision stamp on
every analysis held, so an analysis is never read for a body it does not
describe

## the writer

every edit of a body goes through the body's functions (`mirl.ir.body`). each
appends the changes it makes to the body's journal (`mirl.ir.journal`) as it
makes them, so the journal holds, in order, everything that changed. a pass
never records a change itself, and never drops or keeps an analysis by hand.
an edit the body's functions cannot describe precisely, as `rewind` or a write
to a definition's operands in place, appends `whole`, which says anything may
have changed. a write in place to an instruction's immediates or flags goes
through `body.noted`, which names the instruction's block.

the entries are:

| entry | what changed |
|---|---|
| `whole` | anything |
| `values` | what values are: types, definitions, proofs and promises, the entry's parameters |
| `records` | value binding records only |
| `contents{k}` | the instructions block `k` places, or their operations, operands, results, edge arguments, metadata or order, and no edge's target |
| `moved{from, to}` | instructions holding no edge moved between or within blocks, unchanged |
| `linked{from, to}` | an edge from an instruction placed in `from` to `to` was added, once per edge |
| `unlinked{from, to}` | such an edge was removed, once per edge |
| `made{k}` | a block was made, empty and entered by nothing |
| `erased{k}` | a block was erased |

an edit that moves an instruction holding edges between blocks appends the
`unlinked` and `linked` entries of its edges as well as `moved`. the edges of
detached instructions are not part of the graph and append nothing until the
instruction is placed.

## revisions

a journal's revision is the count of entries ever appended. it only grows,
and a body dropped and made again starts past the revision it had, so no
revision names two states of one body. the journal keeps entries only while a
cache holds an analysis of the body (`open`, `close`), and drops the ones every
analysis held has read past (`trim`). a reader whose revision falls before the
first entry kept gets no history (`since` answers none) and computes afresh.

## the cache

each analysis held records the revision it answers for. `cache.get` serves it
as is where the body stands at that revision. otherwise it brings the rows it
needs up to date first, then hands the row the entries since its revision:

- the row's `update` applies them in place and answers true, so the analysis
  now answers exactly as a new compute would, and takes the current revision
- or answers false, or the row has no `update`, or the journal has no history
  that far back, and the analysis is dropped with every one that needs it and
  computed again

so a stale read is impossible by construction: every read goes through `get`,
and `get` never answers for a revision other than the body's. a pointer a pass
held from an earlier `get` stays valid only while the analysis is updated in
place. a pass that edits reads the analysis again before it trusts it.

the driver settles each function a pass changed (`cache.settle`): analyses of
rows with no `update` that the body moved past are dropped there, the rest
are brought up to date when next read.

the only drop outside the journal is a change to what an analysis reads
beside the body, the call graph's facts (`mirl.opt.effects`), which drops the
analyses of the functions whose callees' effects changed.

## what each row derives

| row | dirty part | update |
|---|---|---|
| graph | sources of `linked`, `unlinked`, `erased`, and blocks made | successor lists of dirty blocks read from the body, every other block's taken from the graph, the graph rebuilt in place over them, no walk of the body |
| dominance | targets of `linked`, `unlinked`, blocks made | a full depth first walk for the exact reverse postorder, the dominators iterated only over the blocks the changed edges reach, tree and frontiers regrouped in place (`dominance.update`) |
| loops | any change of edges or blocks | found again in place over the graph and dominance brought up to date, since their order follows the walk |
| addresses | blocks of `contents`, carried along `moved` | stands unless a dirty block reached a slot when found or reaches one now. a move changes no operand, so it only notes its target may now reach one |
| slots | blocks of `contents`, sources of `moved`, edges where the function has a slot | stands unless a dirty block reached a slot since the addresses were found |
| fresh | anything but `moved` and `records` | stands across moves and records, computed again otherwise |
| structure | any change of edges or blocks | stands while no edge or block changes |
| ranges, memory | none | they hold no fact of the body past a query, and read through the rows they need, which the cache brings up to date first |
| liveness, inductions | everything | no `update`: computed again after any change |

`whole` and `values` make every row with an `update` compute again, but the
graph, dominance, loops and structure, which ignore `values`.

## checking

a debug build of mirl run with `--verify` checks every update: after a row
brings an analysis up to date, a cache of its own computes the same analysis
afresh, the row's `same` compares the two by what they answer, and a
difference traps. `settle` brings every analysis held up to date when it
checks, so an update no later pass reads is compared too. a release build
never checks.

## adding a row

a row states its `needs`, `compute` and `release`, and, where it can do
better than computing again, an `update` that derives its dirty part from the
entries and a `same` that compares what it answers. an `update` that cannot
bound its work answers false. it never caps by size.
