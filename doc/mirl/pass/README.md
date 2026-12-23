[mirl](../README.md) / **pass**

# mirl.pass

| Module | |
| :--- | :--- |
| [`analysis`](analysis.md) | the analysis registry: the analyses a pass may ask of a function |
| [`cache`](cache.md) | the analysis cache: each analysis of a function computed on request, kept, and brought up to date from the body's journal before it is read again |
| [`driver`](driver.md) | the driver: one pass, one row or a whole schedule over a module |
| [`failure`](failure.md) | why a run of the schedule stopped |
| [`pipeline`](pipeline.md) | the choice of a pipeline: the rows of a schedule a build and its setting run |
| [`record`](record.md) | the pass record: what every pass declares of itself, once, in its own module |
| [`refusal`](refusal.md) | why a pass or an analysis refused a function or a module, the level below a run's failure, which names the pass and the function |
| [`rows`](rows.md) | the neutral schedule: the rows every target runs, one row per step, in order |
| [`schedule`](schedule.md) | the schedule: tables of rows, and the one walk that checks them |
| [`setting`](setting.md) | whether a build optimises, and the passes it turns on or off one by one |

| Directory | |
| :--- | :--- |
| [`analysis/`](analysis/README.md) | the analysis registry: the analyses a pass may ask of a function |

