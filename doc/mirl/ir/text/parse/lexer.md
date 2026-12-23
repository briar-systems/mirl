[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **lexer**

# mirl.ir.text.parse.lexer

the tokens of the text form

a lexer reads one token at a time from the text and keeps the line and
column it stands at. white space and line breaks separate tokens and are
otherwise not read, and `#` not followed by `[` starts a comment to the end
of its line. a string is decoded into storage the caller owns, so a token's
text outlives the lexer's position.

Source: [`src/ir/text/parse/lexer.mach`](../../../../../src/ir/text/parse/lexer.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Kind`](#kind) | `def` |  |
| [`Token`](#token) | `rec` | one token |
| [`Comment`](#comment) | `rec` | a comment the lexer passed over |
| [`Lexer`](#lexer) | `rec` | a position in the text |

| Functions | |
| :--- | :--- |
| [`literal_word`](#literal_word) | whether `v` spells one of the words a literal starts with |
| [`init`](#init) | a lexer at the start of text, keeping no comments |
| [`next`](#next) | the next token, an END token once the text is read |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `END` | `Kind` | `0` |  |
| `WORD` | `Kind` | `1` |  |
| `UINT` | `Kind` | `2` |  |
| `STRING` | `Kind` | `3` |  |
| `EQUALS` | `Kind` | `4` |  |
| `COMMA` | `Kind` | `5` |  |
| `COLON` | `Kind` | `6` |  |
| `ASCRIBE` | `Kind` | `7` |  |
| `SEMI` | `Kind` | `8` |  |
| `LPAREN` | `Kind` | `9` |  |
| `RPAREN` | `Kind` | `10` |  |
| `LBRACE` | `Kind` | `11` |  |
| `RBRACE` | `Kind` | `12` |  |
| `LBRACKET` | `Kind` | `13` |  |
| `RBRACKET` | `Kind` | `14` |  |
| `PLUS` | `Kind` | `15` |  |
| `MINUS` | `Kind` | `16` |  |
| `ADDRESS` | `Kind` | `17` |  |
| `SECRET` | `Kind` | `18` |  |
| `DECORATE` | `Kind` | `19` |  |
| `BAD` | `Kind` | `20` |  |
| `LITERAL_WORDS` | `[3]str` | `[3]str{...}` | the words a literal starts with |

## Types

### Kind

```mach
pub def Kind: u8
```

### Token

```mach
pub rec Token {
    kind:   Kind;
    raw:    View;
    text:   View;
    value:  u64;
    wide:   bool;
    note:   str;
    fault:  opt[std.allocator.Error];
    line:   u32;
    column: u32;
}
```

one token

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is |
| `raw` | `View` | its bytes as the text spells them |
| `text` | `View` | a word's spelling, a number's digits and a string's decoded bytes |
| `value` | `u64` | a number's value when it fits |
| `wide` | `bool` | a number does not fit in 64 bits |
| `note` | `str` | why a bad token is bad |
| `fault` | `opt[std.allocator.Error]` | the allocator's refusal while decoding, set on a bad token |
| `line` | `u32` | where it starts, from one |
| `column` | `u32` | the byte of its line it starts at, from one |

### Comment

```mach
pub rec Comment {
    line: u32;
    text: View;
}
```

a comment the lexer passed over

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `u32` | the line it is on |
| `text` | `View` | its bytes from `#` to the end of its line, less trailing white space |

### Lexer

```mach
pub rec Lexer {
    text:     View;
    pos:      usize;
    line:     u32;
    column:   u32;
    a:        *std.allocator.Allocator;
    owned:    *std.collections.vector.Vector[View];
    comments: *std.collections.vector.Vector[Comment];
    lost:     opt[std.allocator.Error];
}
```

a position in the text

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `View` | the whole text |
| `pos` | `usize` | the next byte |
| `line` | `u32` | its line |
| `column` | `u32` | its column |
| `a` | `*std.allocator.Allocator` | the allocator decoded strings are taken from |
| `owned` | `*std.collections.vector.Vector[View]` | every decoded string, for the caller to release |
| `comments` | `*std.collections.vector.Vector[Comment]` | where every comment passed over is kept, nil to keep none |
| `lost` | `opt[std.allocator.Error]` | the allocator's last refusal of a comment to keep, none while every one is kept |

## Functions

### literal_word

```mach
pub fun literal_word(v: View) bool
```

whether `v` spells one of the words a literal starts with

| Parameter | |
| :--- | :--- |
| `v` | the word |
| **returns** | true when it is one of LITERAL_WORDS |

### init

```mach
pub fun init(text: View, a: *std.allocator.Allocator, owned: *std.collections.vector.Vector[View]) Lexer
```

a lexer at the start of text, keeping no comments

### next

```mach
pub fun next(l: *Lexer) Token
```

the next token, an END token once the text is read

