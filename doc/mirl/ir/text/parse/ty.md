[mirl](../../../README.md) / [ir](../../README.md) / [text](../README.md) / [parse](README.md) / **ty**

# mirl.ir.text.parse.ty

reading types and literals

a literal is typed by where it stands, so it is read twice: once by `scan`,
which steps over it and keeps the type it states, if any, and once by
`literal` with the type it has, which builds the constant.

Source: [`src/ir/text/parse/ty.mach`](../../../../../src/ir/text/parse/ty.mach)

Uses types from [`mirl.ir.type.calling`](../../type/calling.md), [`mirl.ir.type.table`](../../type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Traits`](#traits) | `rec` | what a structure or union states of itself before its members: `packed`, then `align` and a power of two, each optional |
| [`Pending`](#pending) | `rec` | a literal not yet typed |

| Functions | |
| :--- | :--- |
| [`keyword`](#keyword) | whether a word is a type word: a type keyword, an integer type or a float's |
| [`starts_type`](#starts_type) | whether a word is one a type starts with: a type word or a typedef's name |
| [`extension`](#extension) | read an extension a signature states after a type, none when it states none |
| [`extended_list`](#extended_list) | read types each with the extension it states, separated by commas, up to a `)` that is left unread, and a last `...` where `variadic` is not nil, which it marks |
| [`results_follow`](#results_follow) | whether a signature's results follow: a type or a parenthesised list of them |
| [`results`](#results) | read a signature's results, one bare or several in parentheses, each with its extension, nothing when none follow |
| [`signature`](#signature) | intern a function type |
| [`named_convention`](#named_convention) | the convention a text names, mink's psabi row of the module's architecture by its name, or that and a bridge role's word |
| [`traits`](#traits-1) | read the traits an aggregate states, at the word after `rec`, `uni` or a typedef's name, and the cases a union states after them |
| [`members`](#members) | the members of a structure or union a typedef or an unnamed aggregate states: each a name, a type and, in a structure, an offset |
| [`aggregate`](#aggregate) | intern the aggregate a list of members makes |
| [`ty`](#ty) | read a type |
| [`pointer`](#pointer) | the plain pointer, which an address literal has when nothing states another |
| [`starts_literal`](#starts_literal) | whether the token being looked at starts a literal rather than a value's name: a number, `-`, `?`, a brace or bracket, a literal word, or a word a bracket or brace follows, which only a type is |
| [`scan`](#scan) | step over a literal, keeping where it starts and the type it states |
| [`typed`](#typed) | read a literal, of the type it states, or else of the type its place gives it, refusing one that neither gives a type |
| [`type_of`](#type_of) | the type a scanned literal has, refusing one nothing gives a type |
| [`literal`](#literal) | read a literal of a type, and its stated type, which is the type given |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NO_TYPE` | `Type` | `0xffffffff` | the handles of a type and a constant that were not read |
| `NO_CONSTANT` | `Constant` | `0xffffffff` |  |
| `VARIADIC` | `str` | `"..."` | the word that ends a variadic signature's parameters |

## Types

### Traits

```mach
pub rec Traits {
    align:  opt[u64];
    packed: bool;
}
```

what a structure or union states of itself before its members: `packed`,
then `align` and a power of two, each optional

| Field | Type | |
| :--- | :--- | :--- |
| `align` | `opt[u64]` | the alignment it states, none for none |
| `packed` | `bool` | whether it is packed |

### Pending

```mach
pub rec Pending {
    at:      Mark;
    stated:  opt[Type];
    address: bool;
    line:    u32;
    column:  u32;
}
```

a literal not yet typed

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `Mark` | where it starts |
| `stated` | `opt[Type]` | the type it states, before its braces or after `::`, none when it states none |
| `address` | `bool` | it is the address of a symbol, which is a plain pointer when nothing gives it a type |
| `line` | `u32` | where it starts |
| `column` | `u32` | where it starts |

## Functions

### keyword

```mach
pub fun keyword(v: View) bool
```

whether a word is a type word: a type keyword, an integer type or a float's

### starts_type

```mach
pub fun starts_type(p: *Parser, v: View) bool
```

whether a word is one a type starts with: a type word or a typedef's name

### extension

```mach
pub fun extension(p: *Parser) mirl.ir.type.table.Extension
```

read an extension a signature states after a type, none when it states none

### extended_list

```mach
pub fun extended_list(p: *Parser, out: *std.collections.vector.Vector[Type], ext: *std.collections.vector.Vector[mirl.ir.type.table.Extension], variadic: *bool)
```

read types each with the extension it states, separated by commas, up to a
`)` that is left unread, and a last `...` where `variadic` is not nil, which
it marks

### results_follow

```mach
pub fun results_follow(p: *Parser) bool
```

whether a signature's results follow: a type or a parenthesised list of them

### results

```mach
pub fun results(p: *Parser, out: *std.collections.vector.Vector[Type], ext: *std.collections.vector.Vector[mirl.ir.type.table.Extension])
```

read a signature's results, one bare or several in parentheses, each with
its extension, nothing when none follow

### signature

```mach
pub fun signature(p: *Parser, line: u32, column: u32, params: *std.collections.vector.Vector[Type], param_ext: *std.collections.vector.Vector[mirl.ir.type.table.Extension], results: *std.collections.vector.Vector[Type], result_ext: *std.collections.vector.Vector[mirl.ir.type.table.Extension], convention: opt[mirl.ir.type.calling.Calling], variadic: bool) Type
```

intern a function type

### named_convention

```mach
pub fun named_convention(p: *Parser, t: Token) opt[mirl.ir.type.calling.Calling]
```

the convention a text names, mink's psabi row of the module's architecture
by its name, or that and a bridge role's word. a name that is no such row
is refused

### traits

```mach
pub fun traits(p: *Parser, structure: bool, cases: *std.collections.vector.Vector[u64]) Traits
```

read the traits an aggregate states, at the word after `rec`, `uni` or a
typedef's name, and the cases a union states after them

| Parameter | |
| :--- | :--- |
| `p` | the parser |
| `structure` | whether the aggregate is a structure, which states no cases |
| `cases` | each case, appended |
| **returns** | the traits |

### members

```mach
pub fun members(p: *Parser, names: *std.collections.vector.Vector[Token], members_: *std.collections.vector.Vector[Type], offsets: *std.collections.vector.Vector[u64]) usize
```

the members of a structure or union a typedef or an unnamed aggregate
states: each a name, a type and, in a structure, an offset

| Parameter | |
| :--- | :--- |
| `p` | the parser, at the `{` |
| `names` | each member's name token, appended |
| `members_` | each member's type, appended |
| `offsets` | each member's offset, appended when it states one |
| **returns** | how many members state an offset |

### aggregate

```mach
pub fun aggregate(p: *Parser, line: u32, column: u32, structure: bool, t: Traits, cases: *std.collections.vector.Vector[u64], members_: *std.collections.vector.Vector[Type], offsets: *std.collections.vector.Vector[u64], placed: usize) Type
```

intern the aggregate a list of members makes

| Parameter | |
| :--- | :--- |
| `p` | the parser |
| `line` | the line of its word, where a refusal stands |
| `column` | the column of its word |
| `structure` | whether it is a structure, a union otherwise |
| `t` | the traits it states |
| `cases` | the cases a union states, empty for none |
| `members_` | the member types |
| `offsets` | the offsets of the members that state one |
| `placed` | how many do |
| **returns** | the type, NO_TYPE where it is refused |

### ty

```mach
pub fun ty(p: *Parser) Type
```

read a type

### pointer

```mach
pub fun pointer(p: *Parser, line: u32, column: u32) Type
```

the plain pointer, which an address literal has when nothing states another

### starts_literal

```mach
pub fun starts_literal(p: *Parser) bool
```

whether the token being looked at starts a literal rather than a value's
name: a number, `-`, `?`, a brace or bracket, a literal word, or a word a
bracket or brace follows, which only a type is

### scan

```mach
pub fun scan(p: *Parser) Pending
```

step over a literal, keeping where it starts and the type it states

### typed

```mach
pub fun typed(p: *Parser, implied: opt[Type]) Constant
```

read a literal, of the type it states, or else of the type its place gives
it, refusing one that neither gives a type

| Parameter | |
| :--- | :--- |
| `p` | the parser, at the literal |
| `implied` | the type its place gives it, none where it gives none |

### type_of

```mach
pub fun type_of(p: *Parser, k: Pending, implied: opt[Type]) opt[Type]
```

the type a scanned literal has, refusing one nothing gives a type

### literal

```mach
pub fun literal(p: *Parser, t: Type) Constant
```

read a literal of a type, and its stated type, which is the type given

