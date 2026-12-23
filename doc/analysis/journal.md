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

so `get` never answers for a revision other than the body's.

## views

what `get` hands out is a view tied to the revision it was read at. every
analysis record carries a stamp (`mirl.ir.stamp`): the function, named by its
index so a module that grows cannot leave it dangling, and the revision the
record answers for. the cache sets the stamp when it computes or updates the
record, and every accessor of the record checks it (`stamp.vouch`). so a pass
that edits and then reads through a record it got before the edit, or through
a slice it took from one, traps in a debug build, and a stale read cannot pass
unseen. a release build checks nothing. a pass that edits reads the analysis
again from the cache, or pins it.

## pins

some passes decide a run of edits over the analyses as they stood when the run
began: a round of rotation over the loops found at its start, a walk of the
dominator tree that merges as it goes. reading those live would compute them
again on every edit and change what the pass decides. such a read is declared:
`cache.pin(c, f, rows)` brings the rows and the rows they need up to date and
holds them, and until `cache.unpin` restores what was pinned before, `get`
hands out the held records as they stood, unchecked by the stamp. the rules:

- a pin names the rows it holds. a row it does not name is read live, and one
  that would be brought up to date over a pinned row the body moved past
  traps, since it would be built over a snapshot
- pins nest, each restoring the set it was given, and hold one function
- `unpin` leaves the held records stamped at the revision they were pinned at,
  so a read through them after the unpin traps until the row is read again
- the pass states in a comment why the snapshot is what it decides over. the
  cache cannot check that, only that every read outside a pin is live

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
| dominance | ends of `linked` and `unlinked` the entry reached, blocks made | the subtree under the nearest common dominator of the changed edges, widened while an edge out of it adds or takes away a path to a block outside, walked again and its dominators found over that walk alone. the tree is relabelled inside the subtree's interval where it fits, so `dominates` stays a compare of two labels (`dominance.update`) |
| loops | any change of edges or blocks | stand while the dominator tree is unchanged, found again in place over the storage they hold otherwise, since their order follows the walk |
| addresses | blocks of `contents`, carried along `moved` | stands unless a dirty block reached a slot when found or reaches one now. a move changes no operand, so it only notes its target may now reach one |
| slots | blocks of `contents`, sources of `moved`, edges where the function has a slot | stands unless a dirty block reached a slot since the addresses were found |
| fresh | anything but `moved` and `records` | stands across moves and records, computed again otherwise |
| structure | any change of edges or blocks | stands while no edge or block changes |
| ranges | none | stand across every edit: each range kept answers only for the revision it was found at, and a query reads through the rows it needs, which the cache brings up to date first |
| memory | none | it holds no fact of the body past a query, and reads through the rows it needs, which the cache brings up to date first |
| liveness, inductions | everything | no `update`: computed again after any change |

`whole` and `values` make every row with an `update` compute again, but the
graph, dominance, loops and structure, which ignore `values`.

the reverse postorder and the ranks over it, the children of each node in
that order, and the dominance frontiers are made only when a reader asks for
them (`analysis.ordered_of`, `analysis.frontier_of`), and an update drops them.
reading one that was not made traps. most edits are read by passes that only
ask whether one block dominates another, which needs none of them.

every update works in storage the analysis keeps across updates, reset by a
generation count, so an update allocates only as the function grows.

loops are found again whole after the dominator tree changes, on purpose. a
local repair was built and measured (#1105, #1424): the dominance recorded the
ends of the edges each update followed and the blocks it moved, and the loops
dropped and found again only those a change could reach, keeping 83% of the
loops across the 32,275 repairs of a mach build. it gained nothing. compiling
all 1,584 of mach's modules took 1,631,290,190,412 instructions against
1,631,018,136,627 without it (+0.017%, within the 9M spread of two runs),
because recording what the dominance moved cost what the loops saved. mach's
functions are small, the loops list their bodies in the order of the whole
graph's walk, which a repair reads anyway, and finding the loops again over
that walk is cheap beside the bookkeeping a repair needs.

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
