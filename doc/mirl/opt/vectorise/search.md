[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **search**

# mirl.opt.vectorise.search

search loops: a loop the pass does not take whose trip, walked from its header, does nothing but step until a test
that varies from trip to trip, has a search extracted ahead of it that runs those trips as a loop the pass takes
(`extract`), the loop itself running from where the search leaves (doc/analysis/vectorise.md)

Source: [`src/opt/vectorise/search.mach`](../../../../src/opt/vectorise/search.mach)

Uses types from [`mirl.pass.refusal`](../../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`extract`](#extract) | extract a search from a loop the pass did not take and take it: the loop's walk is read, a search loop that runs the trips doing nothing but step is made ahead of it, and the search is taken as any loop is |

---

## Functions

### extract

```mach
pub fun extract(x: *Run, ind: *Inductions, n: u32, refused: *std.collections.vector.Vector[Block]) res[Outcome, mirl.pass.refusal.Error]
```

extract a search from a loop the pass did not take and take it: the loop's walk is read, a search loop that runs
the trips doing nothing but step is made ahead of it, and the search is taken as any loop is. where the pass does
not take the search, the extraction is rewound and the function is left as it was. the analyses the caller's run
read answer for the function as it stands only where the outcome is `kept`, and are read again otherwise
(doc/analysis/vectorise.md)

| Parameter | |
| :--- | :--- |
| `x` | the pass's run over the function |
| `ind` | the function's inductions |
| `n` | the loop |
| `refused` | the headers of loops extracted and rewound before, left alone, which a rewind adds the loop's to |
| **returns** | what it did with the loop, or why it was refused |

