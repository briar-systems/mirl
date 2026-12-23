[mirl](../../README.md) / [cli](../README.md) / **cmd**

# mirl.cli.cmd

the command set and dispatch: every command's registration and the route from argv to the
handler of the command the line names. help, --help, -h, --version and the exit codes are
mirl's own, the same as every tool of the toolchain by convention

The directory's root module is [`mirl.cli.cmd`](../cmd.md).

| Module | |
| :--- | :--- |
| [`compile`](compile.md) | `mirl compile <file> [-o <path>] [--emit <kind>]`: compile the text for a target through mirl.target.compile and write one kind of what the compilation makes |
| [`fmt`](fmt.md) | `mirl fmt <file>`: parse the text and print the module in its canonical form, with its comments beside what they were written beside |
| [`help`](help.md) | `mirl help [<command>]`: the overview, or the page of the command named |
| [`verify`](verify.md) | `mirl verify <file>`: parse the text and check the module against the verifier |

