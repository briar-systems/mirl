[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / **parse**

# mirl.ir.text.parse

reading the text form of a module

a text is read in passes over saved positions. the first reads each
statement and declares what it names: typedefs, the debug table, then
globals and functions without their initial values or bodies, so every
symbol exists before one is named. the next reads the initial values, and
the last builds the function bodies.

The directory's root module is [`mirl.ir.text.parse`](../parse.md).

| Module | |
| :--- | :--- |
| [`body`](body.md) | reading a function body |
| [`debug`](debug.md) | reading the debug table |
| [`item`](item.md) | reading the items of a module: typedefs, globals and functions |
| [`lexer`](lexer.md) | the tokens of the text form |
| [`reason`](reason.md) | why the parser refused a text, the level below the refusal that says where |
| [`refusal`](refusal.md) | where the parser refused a text, and why |
| [`state`](state.md) | the parser's state and the pieces every reader is written from |
| [`ty`](ty.md) | reading types and literals |

