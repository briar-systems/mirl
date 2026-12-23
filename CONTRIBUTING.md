# Contributing to mirl

Thank you for your interest in contributing to mirl. Be respectful,
constructive, and professional.


## Building

mirl is built with a released Mach compiler in the range `mach.toml` allows, as
CI does. Install it with mach's script and put `mach` on `PATH`.

```bash
git clone https://github.com/briar-systems/mirl.git
cd mirl
mach dep pull .
mach build .
```

The library artifact is `libmirl`, whose entry is `src/lib/mirl.mach`, and the
program is `mirl`, whose entry is `src/bin/mirl.mach`. `mach build .` builds the
library, and `mach build . -a mirl` writes the program to
`out/linux-x86_64/debug/bin/mirl` on a Linux x86_64 host. `mirl help` lists the
commands and `mirl help <command>` shows one's options. A target is named as
`-t <sys>-<arch>`, as `mach info targets` lists it, with `--env`, `--abi`,
`--isa`, `--ext` and `--code-model` narrowing it.

`doc/ir/opcodes.md` is generated. After a change to the opcode table, rebuild
it with `mach build . -a opcodes` and run the `mirl-opcodes` program it writes
beside `mirl`, redirecting its output to `doc/ir/opcodes.md`.

Dependencies are `[dep.<name>]` tables in `mach.toml`, and the exact commit of
each is its `pin` there. There is no lock file.
`mach dep pull .` realizes the committed pins and `mach dep update` moves them.


## Formatting

```bash
mach fmt --check .
```

The tree is canonical: `mach fmt .` must leave it unchanged before a pull
request is opened.


## Checks

mirl is held correct by the calling conventions and the object and debug format
specifications its rules cite, never by agreement with another compiler. Checks
that need outside tools, such as differential execution of the mach corpus,
wasm-validate, llvm-dwarfdump and the timing-leak harness, run locally and never
in CI. CI builds every artifact and runs the unit tests (`mach test .`), and its
linux x86_64 leg runs the IR corpus below with the `spirv-val` of a pinned Vulkan SDK.

IR text inputs live in `test/ir/` as `*.mirl` files. Each one is valid IR,
verifier-clean. A file starts with its `target` statement and has no version statement,
so no release touches the files. The commands read only whole texts, so a harness
puts the library's version statement, `mirl "<mirl --version>";`, before a file it reads.
`python3 test/run.py` is that harness: once mirl is built (`mach build . -a mirl`) it
compiles every file unoptimised and optimised with `--verify`, for its own target or for
each target a `# targets:` line under its target statement names, and fails on any
refusal. Every SPIR-V module it writes must pass `spirv-val`, so a run that compiles a
file for SPIR-V needs spirv-tools installed and refuses to start without it, unless
`--no-spirv-val` leaves the modules unvalidated. A header line that reads a listing
reads `spirv-dis`'s of such a module. The header is the unbroken run of `# key: value`
lines under the target statement, and the harness fails on a key it does not know, a key
stated twice and a key stated after the header.

CI builds every target once, on linux, then runs the unit tests and the harness on each
host it tests, with the program built for that host, and all hosts must write the same
bytes. A pull request tests linux-x86_64. A release tests every host, and publishes the
very files they ran.


## Branching

- `main` is the only long-lived branch and the target of every pull request.
- `feat/<issue>` and `fix/<issue>` branch off `main` and return to it.
- Releases are `v*` tags on `main`.


## Commits

Commits are small, self-contained, and conventional. The issue number is the
scope:

```
fix(#1234): brief description

Longer explanation if needed.
```

The types are `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `style`,
`ci`, and `perf`. A breaking change marks the type with `!` before the colon:
`feat(#139)!: brief description`. A change with no issue uses `chore: ...` with
no scope, and a release commit is `chore(release): <version>`.


## Pull requests

- Open as a draft targeting `main`, and mark it ready when it is done.
- Link the issue with `Closes #N`.
- Leave `CHANGELOG.md` alone. The changelog is written from the merged
  commits when a release is cut.
- Say briefly what changed and which checks you ran. Every pull request runs
  CI on linux. To test a windows or darwin change before it merges, dispatch
  CI on the branch, which tests every host unless `-f hosts=linux` says
  otherwise.
- Squash merge, so the pull request title is the conventional commit and its
  body the explanation.


## Issues

File issues through the templates and label them across these sets:

- SemVer magnitude: `patch`, `minor`, `major`
- Kind of work: `feature`, `fix`, `removal`, `chore`, `performance`
- Where: `testing`, `tooling`, `doc`
- Severity and state: `critical`, `blocked`, `parked`, `security`
- Discussion: `discussion`

There are no milestones. Work in flight is an open draft pull request, `parked`
marks an issue deliberately set aside until something changes, and every other
open issue is backlog. Themes are epic issues with native sub-issues.


## Versioning

mirl follows [semantic versioning](https://semver.org/). A release bump updates
`[project].version` in `mach.toml` in a `chore(release): X.Y.Z` pull request,
and the tag `vX.Y.Z` is created on its merge commit on `main`. CD refuses a tag
that is not on `main`.


## License

By contributing, you agree that your contributions will be licensed under the
[MIT License](LICENSE).
