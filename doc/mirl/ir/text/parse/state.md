[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **state**

# mirl.ir.text.parse.state

the parser's state and the pieces every reader is written from

a parser keeps the first refusal, after which every read answers a stand-in
and every advance is skipped, so a caller reads one outcome at the end.

the text is read in passes over saved positions: a pass declares what later
passes name, so a name is resolved by looking it up and never by guessing.

Source: [`src/ir/text/parse/state.mach`](../../../../../src/ir/text/parse/state.mach)

Uses types from [`mirl.ir.text.parse.reason`](reason.md), [`mirl.ir.text.parse.refusal`](refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Scope`](#scope) | `def` | a name each kind of debug entry and each value and block of the function being read is bound by, and the index it stands for |
| [`Typedef`](#typedef) | `rec` | a typedef's type and the run of its member names |
| [`Mark`](#mark) | `rec` | a saved position, to read a stretch of text again |
| [`Parser`](#parser) | `rec` | one reading of a text |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a parser over text, reading its first token |
| [`attach`](#attach) | read into a module, which must outlive the parser and be made once the header has named its target |
| [`dnit`](#dnit) | give back everything the parser holds |
| [`ok`](#ok) | whether the text has been well formed so far |
| [`fail_at`](#fail_at) | refuse at a position, unless a refusal is already kept |
| [`fail`](#fail) | refuse at the token being looked at |
| [`expected`](#expected) | refuse because something else was expected here |
| [`refuse_alloc`](#refuse_alloc) | keep the allocator's refusal of storage |
| [`push`](#push) | push onto a vector, refusing when the allocator does |
| [`built`](#built) | refuse when the builder has been refused, at a position |
| [`advance`](#advance) | read the next token |
| [`note`](#note) | mark that a statement starting on a line made an anchor, when the text's comments are kept |
| [`mark`](#mark-1) | save the position of the token being looked at |
| [`rewind`](#rewind) | go back to a saved position |
| [`is`](#is) | whether the token being looked at is of a kind |
| [`is_word`](#is_word) | whether the token being looked at is a word spelled as s |
| [`accept`](#accept) | read a token of a kind if one is there |
| [`accept_word`](#accept_word) | read a word spelled as s if one is there |
| [`expect`](#expect) | read a token of a kind, or refuse naming what was expected |
| [`expect_word`](#expect_word) | read a word spelled as s, or refuse |
| [`expect_end`](#expect_end) | read the `;` that ends a statement |
| [`next_is`](#next_is) | whether the token after the one being looked at is of a kind |
| [`number`](#number) | read a number that fits in 64 bits |
| [`number32`](#number32) | read a number that fits in 32 bits |
| [`name`](#name) | read a name written as a word or a string |
| [`unnamed`](#unnamed) | whether a name is spelled as the text spells an entity with no name of its own: a leading byte and decimal digits |
| [`skip_group`](#skip_group) | read from an opening bracket past the one that closes it |
| [`skip_statement`](#skip_statement) | read up to the `;` that ends the statement, outside any brackets, and leave it unread |
| [`define`](#define) | bind a name in a scope to an index, refusing a name already bound |
| [`lookup`](#lookup) | the index a name is bound to, or none |
| [`resolve`](#resolve) | the index a name is bound to, refusing at the token a name nothing defines |
| [`rebind`](#rebind) | rebind a bound name to another index |
| [`member`](#member) | the member a name names of a type a typedef of this text writes, none when no typedef names the type or none of its members is spelled so |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `UNBUILT` | `u32` | `0xffffffff` | the index of a value whose instruction is not built yet |

## Types

### Scope

```mach
pub def Scope: std.collections.map.MapBy[View, u32]
```

a name each kind of debug entry and each value and block of the function
being read is bound by, and the index it stands for

### Typedef

```mach
pub rec Typedef {
    type:  u32;
    first: usize;
    count: usize;
}
```

a typedef's type and the run of its member names

| Field | Type | |
| :--- | :--- | :--- |
| `type` | `u32` | the type's index |
| `first` | `usize` | where its member names start |
| `count` | `usize` | how many it writes |

### Mark

```mach
pub rec Mark {
    lex:  Lexer;
    tok:  Token;
    last: u32;
}
```

a saved position, to read a stretch of text again

### Parser

```mach
pub rec Parser {
    a:        *std.allocator.Allocator;
    lex:      Lexer;
    tok:      Token;
    failed:   opt[mirl.ir.text.parse.refusal.Error];
    m:        *Module;
    b:        Builder;
    owned:    std.collections.vector.Vector[View];
    files:    Scope;
    places:   Scope;
    dtypes:   Scope;
    routines: Scope;
    scopes:   Scope;
    vars:     Scope;
    stated:   Scope;
    types:    Scope;
    named:    std.collections.vector.Vector[Typedef];
    members:  std.collections.vector.Vector[View];
    values:   Scope;
    blocks:   Scope;
    fn:       u32;
    last:     u32;
    notes:    *Notes;
    into:     bool;
    bind:     bool;
}
```

one reading of a text

| Field | Type | |
| :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | the allocator everything the parser makes is taken from |
| `lex` | `Lexer` | where the next token is read from |
| `tok` | `Token` | the token being looked at |
| `failed` | `opt[mirl.ir.text.parse.refusal.Error]` | the first refusal, none while the text is well formed |
| `m` | `*Module` | the module being made |
| `b` | `Builder` | the builder every record of it is made through |
| `owned` | `std.collections.vector.Vector[View]` | the names decoded from quoted strings |
| `files` | `Scope` | the names of source files |
| `places` | `Scope` | the names of source locations |
| `dtypes` | `Scope` | the names of debug types |
| `routines` | `Scope` | the names of the debug table's functions |
| `scopes` | `Scope` | the names of debug scopes |
| `vars` | `Scope` | the names of variables |
| `stated` | `Scope` | the labels of the declarations calls state their callees keep |
| `types` | `Scope` | the names typedefs give types |
| `named` | `std.collections.vector.Vector[Typedef]` | each typedef's type and where its member names start in members |
| `members` | `std.collections.vector.Vector[View]` | the member names each typedef writes, in order |
| `values` | `Scope` | the names of the values of the function being read, which hold UNBUILT until the instruction giving them is built |
| `blocks` | `Scope` | the names of its blocks |
| `fn` | `u32` | the function whose body is being read |
| `last` | `u32` | the line of the token read before the one being looked at |
| `notes` | `*Notes` | where the start of each statement is marked, nil when the text's comments are not kept |
| `into` | `bool` | the text is read into a module that already holds others (`parse.parse_into`), whose own directory a text's never replaces |
| `bind` | `bool` | a name the module already holds is bound to its symbol, and a body is an available copy of another module's definition (`parse.Into`) |

## Functions

### init

```mach
pub fun init(p: *Parser, a: *std.allocator.Allocator, text: View)
```

a parser over text, reading its first token

| Parameter | |
| :--- | :--- |
| `p` | where the parser is made, which must not move while it is used |
| `a` | the allocator |
| `text` | the text, which must outlive the parser |

### attach

```mach
pub fun attach(p: *Parser, m: *Module)
```

read into a module, which must outlive the parser and be made once the
header has named its target

### dnit

```mach
pub fun dnit(p: *Parser)
```

give back everything the parser holds

### ok

```mach
pub fun ok(p: *Parser) bool
```

whether the text has been well formed so far

### fail_at

```mach
pub fun fail_at(p: *Parser, line: u32, column: u32, r: mirl.ir.text.parse.reason.Error)
```

refuse at a position, unless a refusal is already kept

### fail

```mach
pub fun fail(p: *Parser, r: mirl.ir.text.parse.reason.Error)
```

refuse at the token being looked at

### expected

```mach
pub fun expected(p: *Parser, what: str)
```

refuse because something else was expected here

### refuse_alloc

```mach
pub fun refuse_alloc(p: *Parser, e: std.allocator.Error)
```

keep the allocator's refusal of storage

### push

```mach
pub fun push[T](p: *Parser, v: *std.collections.vector.Vector[T], item: T)
```

push onto a vector, refusing when the allocator does

### built

```mach
pub fun built(p: *Parser, line: u32, column: u32)
```

refuse when the builder has been refused, at a position

### advance

```mach
pub fun advance(p: *Parser)
```

read the next token

### note

```mach
pub fun note(p: *Parser, line: u32, anchor: Anchor)
```

mark that a statement starting on a line made an anchor, when the text's
comments are kept

### mark

```mach
pub fun mark(p: *Parser) Mark
```

save the position of the token being looked at

### rewind

```mach
pub fun rewind(p: *Parser, at: Mark)
```

go back to a saved position

### is

```mach
pub fun is(p: *Parser, kind: Kind) bool
```

whether the token being looked at is of a kind

### is_word

```mach
pub fun is_word(p: *Parser, s: str) bool
```

whether the token being looked at is a word spelled as s

### accept

```mach
pub fun accept(p: *Parser, kind: Kind) bool
```

read a token of a kind if one is there

### accept_word

```mach
pub fun accept_word(p: *Parser, s: str) bool
```

read a word spelled as s if one is there

### expect

```mach
pub fun expect(p: *Parser, kind: Kind, what: str) Token
```

read a token of a kind, or refuse naming what was expected

### expect_word

```mach
pub fun expect_word(p: *Parser, s: str)
```

read a word spelled as s, or refuse

### expect_end

```mach
pub fun expect_end(p: *Parser)
```

read the `;` that ends a statement

### next_is

```mach
pub fun next_is(p: *Parser, kind: Kind) bool
```

whether the token after the one being looked at is of a kind

### number

```mach
pub fun number(p: *Parser) u64
```

read a number that fits in 64 bits

### number32

```mach
pub fun number32(p: *Parser) u32
```

read a number that fits in 32 bits

### name

```mach
pub fun name(p: *Parser, what: str) Token
```

read a name written as a word or a string

### unnamed

```mach
pub fun unnamed(v: View, lead: u8) bool
```

whether a name is spelled as the text spells an entity with no name of its
own: a leading byte and decimal digits

### skip_group

```mach
pub fun skip_group(p: *Parser)
```

read from an opening bracket past the one that closes it

### skip_statement

```mach
pub fun skip_statement(p: *Parser)
```

read up to the `;` that ends the statement, outside any brackets, and leave
it unread

### define

```mach
pub fun define(p: *Parser, s: *Scope, what: str, t: Token, index: u32)
```

bind a name in a scope to an index, refusing a name already bound

### lookup

```mach
pub fun lookup(s: *Scope, nm: View) opt[u32]
```

the index a name is bound to, or none

### resolve

```mach
pub fun resolve(p: *Parser, s: *Scope, what: str, t: Token) u32
```

the index a name is bound to, refusing at the token a name nothing defines

### rebind

```mach
pub fun rebind(p: *Parser, s: *Scope, nm: View, index: u32)
```

rebind a bound name to another index

### member

```mach
pub fun member(p: *Parser, type: u32, name: View) opt[u32]
```

the member a name names of a type a typedef of this text writes, none when
no typedef names the type or none of its members is spelled so

