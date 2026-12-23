[mirl](../README.md) / **cli**

# mirl.cli

| Module | |
| :--- | :--- |
| [`build`](build.md) | what `mirl compile` reads of the line beside the output, the target, the setting, the float relaxations and the product, and how it reports a build or a schedule that failed |
| [`cmd`](cmd.md) | the command set and dispatch: every command's registration and the route from argv to the handler of the command the line names |
| [`command`](command.md) | what a command is to the program: its std.args registration, its handler, and the context the handler runs in |
| [`diagnostic`](diagnostic.md) | the program's own causes beside mirl's failures: why the host refused a file or a write |
| [`exit`](exit.md) | the exit codes the program returns, the same as every tool of the toolchain by convention |
| [`flag`](flag.md) | the values every occurrence of a repeating flag gives, read through std.args |
| [`help`](help.md) | the program's help: a command's page, or the overview as the root's, rendered by std.args.help from the line that matched it |
| [`layout`](layout.md) | how every line the command line prints for a person is laid out, in the one output language of the toolchain mach states: results, and the one written form of a duration, a size and a count |
| [`readout`](readout.md) | what a command writes for a person while it runs, in the toolchain's one output language: a result on stdout for what it did, the same at every level; under -v a log line on stderr for each stage as it closes, and under -vv a line for each function a stage finished and the target's facts; each diagnostic a block on stderr with a blank line owed after it; and on a terminal a live line saying what runs now |
| [`source`](source.md) | the text of the file a command's operand names, and its parse as a module |
| [`target`](target.md) | the target a command compiles for: the module's own target statement, or the one -t spells with the narrowing flags, which mink's catalog parses and resolves and masc's instruction set checks |

| Directory | |
| :--- | :--- |
| [`cmd/`](cmd/README.md) | the command set and dispatch: every command's registration and the route from argv to the handler of the command the line names |

