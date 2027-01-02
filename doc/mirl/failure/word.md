[mirl](../README.md) / [failure](README.md) / **word**

# mirl.failure.word

the wording of every failure of mirl's, from its outer case to its leaf, and the report of what refused

each function words one error and the errors it holds, naming the function, the value, the type and the
pass it holds, and answers its report (`mirl.failure.report`), whose rule is the one the source or the target
breaks and whose class is internal for what neither can clear. the allocator's refusal is classed apart, by
`starved`, wherever it stands in the chain

Source: [`src/failure/word.mach`](../../../src/failure/word.mach)

Uses types from [`mirl.ct`](../ct.md), [`mirl.ir.module`](../ir/module.md), [`mirl.opt.offer`](../opt/offer.md), [`mirl.pass.failure`](../pass/failure.md), [`mirl.pass.refusal`](../pass/refusal.md), [`mirl.target.basis`](../target/basis.md), [`mirl.target.family`](../target/family.md), [`mirl.target.remark`](../target/remark.md), [`mirl.verify.failure`](../verify/failure.md).

| Functions | |
| :--- | :--- |
| [`failed`](#failed) | report a failed compilation: a target no family serves, a family that writes no image or no listing, a module a pass or a stage refuses and a module holding an opcode its target's family does not serve are refused input, a build that was not opened is reported by `unopened`, the extensions a function names past the build's that were not opened by `widened`, a module stating extensions its build does not add is refused input, the module's text after the schedule that was not written by `unprinted`, a refusal of storage is the environment's, and anything else is internal |
| [`walked`](#walked) | word one function the walk of its encoded code refused |
| [`pass_failed`](#pass_failed) | report a failed run: a module the verifier refuses, a pass that refuses what the source or the target asks and a loop left scalar that must not be are refused input, a refusal of storage is the environment's, and anything else is an internal failure of the pipeline |
| [`offer_failed`](#offer_failed) | an offer of a module's bodies that was not made, or not read into an importer's module: a defect of the offer, or the allocator's refusal |
| [`why`](#why) | why a pass refused, `why ...`, with what the refusal names |
| [`unopened`](#unopened) | report a build that was not opened, and the exit code: a target mirl carries no convention for, an extension the instruction set does not know, extensions added to a target with no baseline and added extensions that conflict are refused input, a refusal of storage is the environment's, and anything else is an internal failure |
| [`foreign`](#foreign) | report an instruction whose opcode row the target does not admit, by its opcode, with the exit code: refused input when the module held it, and internal when the schedule left it |
| [`refused_verify`](#refused_verify) | report a verifier refusal: the rule it broke, the fact, the source place of the instruction it names, and the symbol it is in |
| [`detail`](#detail) | a verifier refusal under another headline: the rule, the fact, the source place of the instruction it names, and the symbol it is in |
| [`remark`](#remark) | a remark under the line `o` leads with: what was missed and why, its function and place, and the evidence of its cause, each line of its own |
| [`applied`](#applied) | what was made under the line `o` leads with: the optimization and how far it went, its function and place |

---

## Functions

### failed

```mach
pub fun failed(o: *Out, m: *mirl.ir.module.Module, t: *Target, added: Slice[str], e: mirl.target.family.Error) Report
```

report a failed compilation: a target no family serves, a family that
writes no image or no listing, a module a pass or a stage refuses and a
module holding an opcode its target's family does not serve are refused
input, a build that was not opened is reported by `unopened`, the extensions
a function names past the build's that were not opened by `widened`, a
module stating extensions its build does not add is refused input, the
module's text after the schedule that was not written by `unprinted`, a
refusal of storage is the environment's, and anything else is internal

### walked

```mach
pub fun walked(o: *Out, m: *mirl.ir.module.Module, unmet: mirl.ct.Error) Report
```

word one function the walk of its encoded code refused

### pass_failed

```mach
pub fun pass_failed(o: *Out, m: *mirl.ir.module.Module, e: mirl.pass.failure.Error) Report
```

report a failed run: a module the verifier refuses, a pass that refuses what
the source or the target asks and a loop left scalar that must not be are
refused input, a refusal of storage is the environment's, and anything else
is an internal failure of the pipeline

### offer_failed

```mach
pub fun offer_failed(o: *Out, m: *mirl.ir.module.Module, e: mirl.opt.offer.Error) Report
```

an offer of a module's bodies that was not made, or not read into an importer's module: a defect of the offer, or the
allocator's refusal

### why

```mach
pub fun why(o: *Out, m: *mirl.ir.module.Module, w: mirl.pass.refusal.Error)
```

why a pass refused, `why ...`, with what the refusal names

### unopened

```mach
pub fun unopened(o: *Out, t: *Target, added: Slice[str], e: mirl.target.basis.Error) Report
```

report a build that was not opened, and the exit code: a target mirl
carries no convention for, an extension the instruction set does not know,
extensions added to a target with no baseline and added extensions that
conflict are refused input, a refusal of storage is the environment's, and
anything else is an internal failure

| Parameter | |
| :--- | :--- |
| `o` | where the words go |
| `t` | the target the build was to open for |
| `added` | the extensions the build added |
| `e` | why the build was not opened |
| **returns** | the report of the failure |

### foreign

```mach
pub fun foreign(o: *Out, m: *mirl.ir.module.Module, what: str, f: mirl.target.family.Foreign, class: Class) Report
```

report an instruction whose opcode row the target does not admit, by its
opcode, with the exit code: refused input when the module held it, and
internal when the schedule left it

### refused_verify

```mach
pub fun refused_verify(o: *Out, m: *mirl.ir.module.Module, f: mirl.verify.failure.Failure) Report
```

report a verifier refusal: the rule it broke, the fact, the source place of
the instruction it names, and the symbol it is in

### detail

```mach
pub fun detail(o: *Out, m: *mirl.ir.module.Module, f: mirl.verify.failure.Failure)
```

a verifier refusal under another headline: the rule, the fact, the source
place of the instruction it names, and the symbol it is in

### remark

```mach
pub fun remark(o: *Out, m: *mirl.ir.module.Module, r: mirl.target.remark.Remark)
```

a remark under the line `o` leads with: what was missed and why, its function and place, and the evidence of its
cause, each line of its own

### applied

```mach
pub fun applied(o: *Out, m: *mirl.ir.module.Module, a: mirl.target.remark.Applied)
```

what was made under the line `o` leads with: the optimization and how far it went, its function and place

