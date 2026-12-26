# mirl

Version 0.35.10.

| Artifact | Kind | Entry |
| :--- | :--- | :--- |
| `libmirl` | `static` | [`mirl.lib.mirl`](lib/mirl.md) |
| `mirl` | `bin` | [`mirl.bin.mirl`](bin/mirl.md) |
| `opcodes` | `bin` | [`mirl.bin.opcodes`](bin/opcodes.md) |

| Directory | |
| :--- | :--- |
| [`base/`](base/README.md) |  |
| [`bin/`](bin/README.md) |  |
| [`build/`](build/README.md) |  |
| [`cli/`](cli/README.md) |  |
| [`ct/`](ct/README.md) | constant time: the question a constant-time function's code asks of masc |
| [`debug/`](debug/README.md) |  |
| [`failure/`](failure/README.md) | mirl's failures worded for a reader, from the outer case to the leaf, each with its report: the class a tool's exit code follows, the rule a refusal breaks, what it is about and where it stands |
| [`fold/`](fold/README.md) |  |
| [`ir/`](ir/README.md) |  |
| [`legal/`](legal/README.md) |  |
| [`lib/`](lib/README.md) |  |
| [`machine/`](machine/README.md) |  |
| [`opt/`](opt/README.md) |  |
| [`pass/`](pass/README.md) |  |
| [`structure/`](structure/README.md) |  |
| [`target/`](target/README.md) |  |
| [`transform/`](transform/README.md) |  |
| [`verify/`](verify/README.md) |  |

| Module | |
| :--- | :--- |
| [`ct`](ct.md) | constant time: the question a constant-time function's code asks of masc |
| [`failure`](failure.md) | mirl's failures worded for a reader, from the outer case to the leaf, each with its report: the class a tool's exit code follows, the rule a refusal breaks, what it is about and where it stands |
| [`promise`](promise.md) | a parameter a function's declaration promises apart, mut or ref (`mirl.ir.function.Fact`, doc/analysis/proofs.md): the row that records the promise as a proof of the body, and the row that checks it at run time |
| [`pure`](pure.md) | the check of a function stated pure (`mirl.ir.function.Fact.pure`): its body reads and writes no memory outside its frame, as the one effects inference finds it (`mirl.opt.effects.impure`) |

Depends on `std`, `mink`, `masc`, `yaml`, `deflate`, `zstd`.
