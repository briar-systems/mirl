[mirl](../../README.md) / [opt](../README.md) / **vectorise**

# mirl.opt.vectorise

loop vectorisation, the pass `VECTORISE`: `visit` sweeps a function's loops, and each loop gets one attempt
(`attempt`): the loop taken in a vector form (`mirl.opt.vectorise.loop.take`), or else a search extracted from it
and taken (`mirl.opt.vectorise.search.extract`), and its outcome is reported once. a loop around one that stays scalar
may run its own trips side by side instead (`take_nest`). the forms, their plans and the code they generate sit in the
modules under `mirl.opt.vectorise`, and the design is in doc/analysis/vectorise.md

The directory's root module is [`mirl.opt.vectorise`](../vectorise.md).

| Module | |
| :--- | :--- |
| [`access`](access.md) | stream indices, distance tests and entry guards |
| [`base`](base.md) | queries shared by vector analysis and emission |
| [`bound`](bound.md) | the handover from a vector form to the scalar loop it stands for: whether the code enters that loop or passes it by (`go_on`), and the value binding records of the loop on the way |
| [`bulk`](bulk.md) | lower contiguous transfers to copies and fills |
| [`choose`](choose.md) | width selection and cost of guarded vector loops |
| [`extreme`](extreme.md) | minimums and maximums of a loop's lanes |
| [`flags`](flags.md) | reduce a group of flags already packed in one byte, without treating the byte as a stream of the bit loop |
| [`generate`](generate.md) | emit vector operations and exit masks |
| [`levels`](levels.md) | width and tail eligibility |
| [`loop`](loop.md) | apply the chosen vector plan and reconnect the loop |
| [`model`](model.md) |  |
| [`nest`](nest.md) | lanes of a loop around another loop: several outer trips run side by side, each with its own inner loop, which runs as many trips for each, or as many as each lane's data make (`nest.parting`) |
| [`pairs`](pairs.md) | the pairs of accesses whose order a vector trip changes |
| [`pick`](pick.md) | steps that choose lanes by a mask |
| [`plan`](plan.md) | legality and construction of vector steps |
| [`price`](price.md) | what a trip of a loop takes in instructions, as it is and at the lanes of a level |
| [`reduce`](reduce.md) | recognise reductions and plan their accumulators |
| [`route`](route.md) | target support for packed operations and masks |
| [`search`](search.md) | search loops: a loop the pass does not take whose trip, walked from its header, does nothing but step until a test that varies from trip to trip, has a search extracted ahead of it that runs those trips as a loop the pass takes (`extract`), the loop itself running from where the search leaves (doc/analysis/vectorise.md) |
| [`shape`](shape.md) |  |
| [`slide`](slide.md) | loads of one array a level's loop forms by sliding the vector of another stream of it it carries from trip to trip |
| [`steps`](steps.md) | operands and lane mappings for planned steps |
| [`tail`](tail.md) | emit packed loops and reconnect scalar exits |

| Directory | |
| :--- | :--- |
| [`nest/`](nest/README.md) | lanes of a loop around another loop: several outer trips run side by side, each with its own inner loop, which runs as many trips for each, or as many as each lane's data make (`nest.parting`) |

