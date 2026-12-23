[mirl](../README.md) / **ct**

# mirl.ct

constant time: the question a constant-time function's code asks of masc

masc's rows are the one source of every constant-time fact, and mirl states
none. a row's class (`masc.core.ct.Class`) says which of its inputs its
timing depends on, under a condition over the selection and the state axes,
and a set's timing (`masc.core.ct.Timing`) says whether its rows are
classified at all. the machine form asks of an instruction the latency
refusal of a secret in one of its inputs, read from its row's class under
the context the function runs under, and masc's walk decides the encoded
bytes under that context. a selection an inline block states adds rows to
what the walk decodes and never to what a row's timing is asked under, as
`check` says. constant-time code is compiled with every timing
mode the guarantee may assume taken as on (`assume`, mach#3872): dit=on on
aarch64, doitm=on on x86-64 and the zkt and zvkt extensions on riscv. how each comes to
hold is one table, `MODES`: the system sets doitm for every process, a
constant-time function switches dit on around its own code with the rows
its set's switch of the value states (`masc.core.switch`, placed through
`mirl.legal.timing` and selection), and zkt and zvkt are the hardware's
promises, which nothing sets. a function's mode (`mirl.ir.function.ConstantTime`) decides
how the walk reads the code. a soft function holds under every mode the
processor offers, best effort (mach briar-systems/mach#4881): the walk reads
the code under the build's context with the modes the system sets for every
process (`stated`), and where a row is refused there it reads it again with
the modes switched on or promised. a hard function holds only under the
modes the build guarantees (`guaranteed`): the system's, a switched mode
whose guarantee the build selects, and a promised extension the build
selects, a switched mode's guarantee being what the rows of its switch's
set steps require. code that holds only under a mode the build does not
guarantee is refused, naming the mode's feature (`Answer.unguaranteed`,
`missing`). the answer keys on the set's timing through
`ct.required`: a set that classifies its rows holds the requirement for the
code its walk clears, one whose timing is not guaranteed, as wasm, compiles
the code with the warning masc words once (`ct.UNGUARANTEED`), and one that
classifies none, as spir-v, refuses the requirement with the record masc
words once. code of a typed stream, as wasm's, is walked under a context
whose stream the caller has entered into the function it is the body of.
code the walk cannot follow on a set whose timing is not guaranteed
compiles with the warning as not verified, its discipline kept by mirl's own
passes. the walk's seeds, its declassify points, the model of each call its
code makes and the secrecy the machine form asks about are the caller's. a
secret reaching a callee whose model states it is not checked constant time
is refused, naming the callee where the call names one.

every site that refuses constant-time code reports the one record here,
`Refused`, which carries masc's refusal and where in a function it stands:
the ir's oblivious check (`mirl.ct.oblivious`), the machine form's latency
check, the walk of the encoded bytes and a pass that cannot keep the
requirement. code the walk cannot follow on a set that classifies its rows
is reported as `Unfollowed`, a function whose own frame reads a slot no
store reaches first as `Stale`, and a hard function whose code needs a mode
the build does not guarantee as `Unguaranteed`. a soft function compiled
with the warning is reported as `Unheld`, which the compilation returns as
data and never writes. a record of a function as a whole points at the
function's source through `location`.

The directory's root module is [`mirl.ct`](../ct.md).

| Module | |
| :--- | :--- |
| [`contract`](contract.md) | the contract a constant-time function is called under, from its declaration alone |
| [`fresh`](fresh.md) | the stale rule's row: a function that requires constant time is refused when its own frame reads a slot no store of it reaches first (`mirl.ct.fresh`), since its walk seeds no frame memory and would take that read as public |
| [`global`](global.md) | the secret globals of a module, as the constant-time walk and the verifier read them |
| [`oblivious`](oblivious.md) | the ir's oblivious check: what a constant-time function may do with a secret |

