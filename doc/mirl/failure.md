[mirl](README.md) / **failure**

# mirl.failure

mirl's failures worded for a reader, from the outer case to the leaf, each with its report: the class a tool's exit
code follows, the rule a refusal breaks, what it is about and where it stands

one rule decides the class: an allocator refusal anywhere in the chain is the environment's, whatever the
outer case says, and otherwise the case that refused decides whether the source can clear it. a front end
and mirl's own commands word every failure through here, so a case is worded where it is added. a front end that
reports storage refused without a word of its own asks for it with `mirl.base.fail.starved`

Source: [`src/failure.mach`](../../src/failure.mach)

Uses types from [`mirl.ct`](ct.md), [`mirl.opt.offer`](opt/offer.md), [`mirl.pass.failure`](pass/failure.md), [`mirl.target.family`](target/family.md), [`mirl.verify.failure`](verify/failure.md).

| Functions | |
| :--- | :--- |
| [`compiled`](#compiled) | word a compilation's failure and report it |
| [`scheduled`](#scheduled) | word a failed run of the pass schedule and report it |
| [`verified`](#verified) | word a verifier refusal of a module read from text and report it, which the source clears |
| [`walked`](#walked) | word one function the walk of constant-time code refused of the several a compilation reports, and report it |
| [`offered`](#offered) | word an offer of a module's bodies that was not made or not read, and report it |

---

## Functions

### compiled

```mach
pub fun compiled(o: *Out, m: *Module, t: *Target, added: Slice[str], e: mirl.target.family.Error) Report
```

word a compilation's failure and report it

| Parameter | |
| :--- | :--- |
| `o` | where the words go |
| `m` | the module the compilation was given |
| `t` | the target it was compiled for |
| `added` | the extensions the build added past the target's |
| `e` | why it failed |
| **returns** | the report of what refused |

### scheduled

```mach
pub fun scheduled(o: *Out, m: *Module, e: mirl.pass.failure.Error) Report
```

word a failed run of the pass schedule and report it

| Parameter | |
| :--- | :--- |
| `o` | where the words go |
| `m` | the module the run was given |
| `e` | why it failed |
| **returns** | the report of what refused |

### verified

```mach
pub fun verified(o: *Out, m: *Module, f: mirl.verify.failure.Failure) Report
```

word a verifier refusal of a module read from text and report it, which the source clears

### walked

```mach
pub fun walked(o: *Out, m: *Module, e: mirl.ct.Error) Report
```

word one function the walk of constant-time code refused of the several a compilation reports, and report it

### offered

```mach
pub fun offered(o: *Out, m: *Module, e: mirl.opt.offer.Error) Report
```

word an offer of a module's bodies that was not made or not read, and report it

| Parameter | |
| :--- | :--- |
| `o` | where the words go |
| `m` | the module the offer was made from or read into |
| `e` | why it was not made or not read |
| **returns** | the report of what refused |

## Forwards

| Name | Kind | From | |
| :--- | :--- | :--- | :--- |
| `report` | `module` | [`mirl.failure.report`](failure/report.md) | what a failure of mirl's states beside its words: its class, the rule the source or the target breaks, what it is about and where it stands |
| `Class` | `tag` | [`mirl.failure.report.Class`](failure/report.md#class) | what a failure's leaf is, which a tool's exit code follows |
| `Report` | `rec` | [`mirl.failure.report.Report`](failure/report.md#report) | a failure as data |
| `Rule` | `tag` | [`mirl.failure.report.Rule`](failure/report.md#rule) | the rule of the source's or the target's a refusal breaks |
| `Subject` | `tag` | [`mirl.failure.report.Subject`](failure/report.md#subject) | what a failure is about beside the function it stands in |
| `text` | `module` | [`mirl.failure.text`](failure/text.md) | the shape of mirl's diagnostics: a headline, the place it points at, and tagged lines under it |
| `Out` | `rec` | [`mirl.failure.text.Out`](failure/text.md#out) | where a failure is worded |

