[mirl](../../README.md) / [ir](../README.md) / [debug](README.md) / **record**

# mirl.ir.debug.record

the records of the debug table: ids, debug type descriptions and source places

no record holds a size or an offset. a producer asks the target's data layout
for those, through the ir type an aggregate names.

Source: [`src/ir/debug/record.mach`](../../../../src/ir/debug/record.mach)

Uses types from [`mirl.ir.type.table`](../type/table.md).

| Type | | |
| :--- | :--- | :--- |
| [`Location`](#location) | `def` | a source location, as an id into its module's debug table |
| [`Scope`](#scope) | `def` | a scope, as an id into its module's debug table |
| [`Binding`](#binding) | `def` | a variable binding, as an id into its module's debug table |
| [`Type`](#type) | `def` | a debug type, as an id into its module's debug table |
| [`File`](#file) | `def` | a source file, as an id into its module's debug table |
| [`Routine`](#routine) | `def` | a function as its source declares it, as an id into its module's debug table |
| [`Position`](#position) | `rec` | where in the source something is |
| [`Lexical`](#lexical) | `rec` | a block of a function's source that variables are declared in |
| [`Inlining`](#inlining) | `rec` | one copy of a function's code inlined at a call |
| [`Enclosing`](#enclosing) | `tag` | what a scope is |
| [`Enclosure`](#enclosure) | `rec` | a scope and the one it stands in |
| [`Subprogram`](#subprogram) | `rec` | how a function's source declares it, which its symbol does not state |
| [`Variable`](#variable) | `rec` | a source variable |
| [`Kind`](#kind) | `tag` | the kinds of debug type |
| [`Encoding`](#encoding) | `tag` | how a base type's bits are read |
| [`Base`](#base) | `rec` | a scalar source type |
| [`Member`](#member) | `rec` | a named part of an aggregate |
| [`Carried`](#carried) | `rec` | where a case's payload is laid out |
| [`Case`](#case) | `rec` | one case of a tagged union |
| [`Tagged`](#tagged) | `rec` | a tagged union, laid out as a structure of a discriminant and the unions its cases' payloads are members of, one or more, each case's payload a member of the one its case names |
| [`Enumerator`](#enumerator) | `rec` | a named value of an enumeration |
| [`Enumeration`](#enumeration) | `rec` | an enumeration |
| [`Array`](#array) | `rec` | an array |
| [`Pointer`](#pointer) | `rec` | a pointer, whose pointee is linked by key at the end of the module |
| [`Function`](#function) | `rec` | a function signature |
| [`Shape`](#shape) | `tag` | the full description of a debug type, what `define` takes and `shape` gives back |
| [`Head`](#head) | `tag` | what an entry is before its members are walked |
| [`Home`](#home) | `tag` | which module describes a debug type |
| [`Entry`](#entry) | `rec` | a debug type to declare |
| [`Declared`](#declared) | `tag` | what `declare` found |

---

## Types

### Location

```mach
pub def Location: u32
```

a source location, as an id into its module's debug table

### Scope

```mach
pub def Scope: u32
```

a scope, as an id into its module's debug table

### Binding

```mach
pub def Binding: u32
```

a variable binding, as an id into its module's debug table

### Type

```mach
pub def Type: u32
```

a debug type, as an id into its module's debug table

### File

```mach
pub def File: u32
```

a source file, as an id into its module's debug table

### Routine

```mach
pub def Routine: u32
```

a function as its source declares it, as an id into its module's debug table

### Position

```mach
pub rec Position {
    file:   File;
    line:   u32;
    column: u32;
}
```

where in the source something is

| Field | Type | |
| :--- | :--- | :--- |
| `file` | `File` | the file |
| `line` | `u32` | the line, from one |
| `column` | `u32` | the column, from one |

### Lexical

```mach
pub rec Lexical {
    opens:  Location;
    origin: opt[Scope];
}
```

a block of a function's source that variables are declared in

| Field | Type | |
| :--- | :--- | :--- |
| `opens` | `Location` | where it opens |
| `origin` | `opt[Scope]` | the block of the inlined function this one is the copy of, itself no copy, or none for a block as its function's source has it |

### Inlining

```mach
pub rec Inlining {
    callee: View;
    call:   opt[Location];
    source: opt[Routine];
}
```

one copy of a function's code inlined at a call

| Field | Type | |
| :--- | :--- | :--- |
| `callee` | `View` | the inlined function's symbol, which names it in every module |
| `call` | `opt[Location]` | where the call was, or none for a call that states no location |
| `source` | `opt[Routine]` | how the inlined function's source declares it, or none for one no source declares |

### Enclosing

```mach
pub tag Enclosing: u8 {
    block:   Lexical;
    inlined: Inlining;
}
```

what a scope is

| Case | Payload | |
| :--- | :--- | :--- |
| `block` | `Lexical` | a block of the source |
| `inlined` | `Inlining` | a function's code inlined at a call |

### Enclosure

```mach
pub rec Enclosure {
    parent: opt[Scope];
    kind:   Enclosing;
}
```

a scope and the one it stands in

the parents of a scope lead out to the body of the function compiled, which is no entry of the table. so a chain of
blocks alone is right for whichever function names it, and an inliner that puts code under a new site gives it
scopes of its own.

| Field | Type | |
| :--- | :--- | :--- |
| `parent` | `opt[Scope]` | the scope around it, or none for one directly in the function's body |
| `kind` | `Enclosing` | what it is |

### Subprogram

```mach
pub rec Subprogram {
    name:     View;
    declared: Location;
    result:   opt[Type];
    external: bool;
}
```

how a function's source declares it, which its symbol does not state

its parameters are the variables that state a position among them.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its source name |
| `declared` | `Location` | where it is declared |
| `result` | `opt[Type]` | the debug type of its result, or none for one that returns nothing |
| `external` | `bool` | code outside its unit may name it |

### Variable

```mach
pub rec Variable {
    name:      View;
    type:      Type;
    declared:  Location;
    parameter: opt[u32];
    scope:     opt[Scope];
    origin:    opt[Binding];
}
```

a source variable

an instruction whose metadata binds it addresses its storage, and a value
binding record at a program point gives its value from that point on.

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its source name |
| `type` | `Type` | its debug type |
| `declared` | `Location` | where it is declared |
| `parameter` | `opt[u32]` | its position among the parameters of the function that declares it, or none for a local |
| `scope` | `opt[Scope]` | the scope it is declared in, or none for one of the function's own body |
| `origin` | `opt[Binding]` | the variable of the inlined function this one is the copy of, itself no copy, or none for a variable as its function's source has it |

### Kind

```mach
pub tag Kind: u8 {
    base;
    structure;
    union;
    tagged;
    enumeration;
    array;
    pointer;
    function;
}
```

the kinds of debug type

### Encoding

```mach
pub tag Encoding: u8 {
    signed;
    unsigned;
    float;
    boolean;
    character;
    address;
}
```

how a base type's bits are read

### Base

```mach
pub rec Base {
    encoding: Encoding;
    width:    u32;
    known_as: opt[View];
}
```

a scalar source type

| Field | Type | |
| :--- | :--- | :--- |
| `encoding` | `Encoding` | how its bits are read |
| `width` | `u32` | its width in bits, at least one |
| `known_as` | `opt[View]` | the name debuggers know it by where that is not its source name, as some tell a format by name alone, none where it is |

### Member

```mach
pub rec Member {
    name:  View;
    type:  Type;
    field: u32;
}
```

a named part of an aggregate

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its source name |
| `type` | `Type` | its debug type |
| `field` | `u32` | the member of the owner's ir type it is laid out as |

### Carried

```mach
pub rec Carried {
    union:  u32;
    member: Member;
}
```

where a case's payload is laid out

| Field | Type | |
| :--- | :--- | :--- |
| `union` | `u32` | the field of the tagged union's layout that is the union holding it |
| `member` | `Member` | the payload, whose field is a member of that union |

### Case

```mach
pub rec Case {
    name:    View;
    value:   u64;
    payload: opt[Carried];
}
```

one case of a tagged union

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its source name |
| `value` | `u64` | the discriminant value that selects it |
| `payload` | `opt[Carried]` | its payload and the union it is a member of, or none |

### Tagged

```mach
pub rec Tagged {
    discriminant: Member;
    cases:        Slice[Case];
}
```

a tagged union, laid out as a structure of a discriminant and the unions its
cases' payloads are members of, one or more, each case's payload a member of
the one its case names

a tagged union whose cases carry no payload may be laid out as its
discriminant alone, with no union of cases, and then no case has a payload.

| Field | Type | |
| :--- | :--- | :--- |
| `discriminant` | `Member` | the member holding the discriminant |
| `cases` | `Slice[Case]` | the cases in source order |

### Enumerator

```mach
pub rec Enumerator {
    name:  View;
    value: u64;
}
```

a named value of an enumeration

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `View` | its source name |
| `value` | `u64` | its bits, read by the enumeration's base encoding |

### Enumeration

```mach
pub rec Enumeration {
    base:        Type;
    enumerators: Slice[Enumerator];
}
```

an enumeration

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `Type` | the base type its values are held in |
| `enumerators` | `Slice[Enumerator]` | its values in source order |

### Array

```mach
pub rec Array {
    element: Type;
    count:   u64;
}
```

an array

| Field | Type | |
| :--- | :--- | :--- |
| `element` | `Type` | the element's debug type |
| `count` | `u64` | the element count |

### Pointer

```mach
pub rec Pointer {
    pointee: View;
    target:  opt[Type];
}
```

a pointer, whose pointee is linked by key at the end of the module

| Field | Type | |
| :--- | :--- | :--- |
| `pointee` | `View` | the key of the pointee's entry |
| `target` | `opt[Type]` | the pointee's entry once linked, or none |

### Function

```mach
pub rec Function {
    params:  Slice[Type];
    results: Slice[Type];
}
```

a function signature

| Field | Type | |
| :--- | :--- | :--- |
| `params` | `Slice[Type]` | the parameter types in order |
| `results` | `Slice[Type]` | the result types in order |

### Shape

```mach
pub tag Shape: u8 {
    base:        Base;
    structure:   Slice[Member];
    union:       Slice[Member];
    tagged:      Tagged;
    enumeration: Enumeration;
    array:       Array;
    pointer:     Pointer;
    function:    Function;
}
```

the full description of a debug type, what `define` takes and `shape` gives back

a structure or union is its members, each laid out as a field of the ir type
the entry was declared with. a slice or name given is copied, and one read
back stays valid for the life of the table.

### Head

```mach
pub tag Head: u8 {
    base:      Base;
    structure: mirl.ir.type.table.Type;
    union:     mirl.ir.type.table.Type;
    tagged:    mirl.ir.type.table.Type;
    enumeration;
    array;
    pointer: View;
    function;
}
```

what an entry is before its members are walked

| Case | Payload | |
| :--- | :--- | :--- |
| `base` | `Base` | a complete scalar |
| `structure` | `mirl.ir.type.table.Type` | an ir structure it is laid out as |
| `union` | `mirl.ir.type.table.Type` | an ir union it is laid out as |
| `tagged` | `mirl.ir.type.table.Type` | an ir structure of a discriminant and a union it is laid out as |
| `pointer` | `View` | the key of its pointee, complete once linked |

### Home

```mach
pub tag Home: u8 {
    shared;
    own;
    outside;
}
```

which module describes a debug type

a type has one home in a program, so it is described once and every other
module names it by its key alone.

| Case | Payload | |
| :--- | :--- | :--- |
| `shared` |  | every module that names it, each alike, as a type no module owns is |
| `own` |  | this module, which every other module names it from |
| `outside` |  | another module, which this one names it from: the entry is complete once declared and gives no members |

### Entry

```mach
pub rec Entry {
    key:  View;
    name: View;
    head: Head;
    home: Home;
}
```

a debug type to declare

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `View` | its identity across modules, supplied by the front end and never derived |
| `name` | `View` | its source name, empty for an anonymous type |
| `head` | `Head` | what it is before its members are walked |
| `home` | `Home` | which module describes it, `outside` only for a structure, union or tagged union |

### Declared

```mach
pub tag Declared: u8 {
    fresh: Type;
    known: Type;
}
```

what `declare` found

| Case | Payload | |
| :--- | :--- | :--- |
| `fresh` | `Type` | a new open entry, whose members the caller walks and then defines |
| `known` | `Type` | the entry already described under that key |

