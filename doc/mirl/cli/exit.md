[mirl](../README.md) / [cli](README.md) / **exit**

# mirl.cli.exit

the exit codes the program returns, the same as every tool of the toolchain by convention

Source: [`src/cli/exit.mach`](../../../src/cli/exit.mach)

| Functions | |
| :--- | :--- |
| [`of`](#of) | the exit code of a failure, by its report's class |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OK` | `i64` | `0` | the command did what it was asked |
| `REFUSED` | `i64` | `1` | refused input: malformed text, a verifier refusal, a bad command line, a file that is not there, or a valid request mirl does not do yet |
| `INTERNAL` | `i64` | `2` | internal failure: a broken invariant |
| `ENVIRONMENT` | `i64` | `3` | environment failure: the allocator refused storage, a file that is there was not read, or the output was not written |

## Functions

### of

```mach
pub fun of(r: Report) i64
```

the exit code of a failure, by its report's class

