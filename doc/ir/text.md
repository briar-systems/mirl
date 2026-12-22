# The text form

A module and its text are interchangeable. The text form is the printed form of a module, written for people and for tests, and a front end may write it instead of calling the builder. It is spelled as mach is wherever the two mean the same thing: declarations, signatures, types, decorators, literals and comments are mach's, and only what mach has no word for is mirl's own.

`mirl.ir.text.item.print(w, m)` writes a module to any `std.io.writer.Writer`, and `mirl.ir.text.equal.same(a, b)` compares two modules for structural equality. `mirl.ir.text.parse.parse(a, text)` reads a text that begins with its version statement into a module, and `mirl.ir.text.parse.parse_body(a, text)` reads a text that has none, as the IR text files under `test/ir` do. `mirl.ir.text.parse.parse_into(m, a, text)` reads a text that has neither a version nor a target statement into a module that already holds other items, as legalisation delivers a helper written in the text form: its names resolve among the module's symbols and its own, and a name the module already holds is refused. A refusal names the line, the column and the reason, and `mirl.ir.text.parse.refusal.describe` spells it.

## Version and stability

The text begins with a version statement that names the version of mirl that wrote it, and only that version reads it. A reader refuses any other version, and a text that does not start with its version statement, naming the version it reads in both refusals. A file under `test/ir` is the other form, read by `parse_body`, and has no version statement.

The text form has no stability or backward compatibility promise. A text written by one version of mirl may not be read by another, and its grammar may change between versions. A tool that must keep IR across versions keeps it in the form of the source that produced it and regenerates the text.

## Comments

A comment is no part of the module, so `parse` drops it and two texts that differ only in comments read as the same module. `mirl.ir.text.parse.parse_noted` keeps them in a `mirl.ir.text.notes.Notes` beside the module, and `mirl.ir.text.item.print_noted` writes them back, which is how `mirl fmt` keeps a file's comments. Each comment is given to the statement it was written beside: a comment on a line of its own to the first statement after it, and one after code to the statement its line belongs to. A statement is an item, a typedef's member, a debug entry, a block's label, an instruction, a binding record, a closing brace or the version, target and language statements, and a comment after the last of them stays at the end of the text. The printer writes each comment on its own line before its statement and the statement's decorators, at the statement's indent, or after the statement at the end of its last line, so a comment moves with what it was written beside when the printer reorders items. A typedef printed on one line is spread over one line per member when a comment stands beside a member or its closing brace.

## Names

A function or global prints by its symbol name, which is unique and means the same in every module. A value, a block, a debug entry, a structure or union type and a member of one print by a name that carries no meaning beyond the text. The printer gives each a name unique among its kind, and a reader takes any name and gives it to what it names. Two modules that differ only in such names are the same module.

## Equality

Two modules are equal when they say the same thing, up to the naming and ordering that carry no meaning.

Equality is **insensitive** to

- the order of functions and of globals, each paired with the one of the same symbol name in the other module,
- the order of a symbol's attributes, compared as a multiset,
- type ids and the names of types and their members, since a type is compared by its structure, and an interned type that nothing names is not compared,
- constant ids, their order and repetition, since a constant is compared by what it is,
- the order and repetition of the target's extensions, compared as a set,
- the names of values and blocks,
- value, instruction and block ids, the order in which blocks were made, and the order of a block's predecessors and of a value's uses,
- debug table ids and order, since a file, location, scope or variable is compared by what it holds wherever it is named and the debug types are compared as a set keyed by their keys,
- the ids of the declarations calls state their callees keep, since each is compared by what it holds wherever a call names it.

Equality is **sensitive** to

- the instructions of a block, in order, and its value binding records, in order and each at the same position among the instructions,
- the entry block, and every other block as the same edge reaches it from the entry,
- a block's parameters, an instruction's operands, immediates, edges, edge arguments and results, aggregate elements, structure members and signature lists, each in order.

Only instructions placed in a block are compared. A detached or erased instruction is in no block and is not part of what the function does, and an erased block is not compared either.

## An example

`<version>` in the first line stands for what `mirl --version` prints, which is the only version that reads the text.

```mach
mirl "<version>";
target { arch: "riscv64", sys: "linux", env: "gnu", abi: "lp64d", isa: "rv64gc" };
language { name: "mach", code: 0x804d };

rec Weight { id: i32; w: i64; }

val weights: [3]Weight = {{1, 10}, {2, 20}, {3, 30}};

#[align(64)]
#[tls(initial_exec)]
pub var counter: i64 = 0;

ext fun printf(ptr) i32;

# sum the second member of n records
pub fun total(items: ptr, n: i64) i64 {
    br head(0, 0);
head(i: i64, acc: i64):
    val more: i1 = lt.u(i, n);
    cbr(more) body, done;
body:
    val item: ptr = ptr.index[[3]Weight](items, i);
    val field: ptr = ptr.member[Weight, member: w](item);
    val w: i64 = load[i64](field);
    val acc_1: i64 = add(acc, w);
    val i_1: i64 = add(i, 1);
    br head(i_1, acc_1);
done:
    ret(acc);
}

#[constant_time(soft)]
#[secret_parameters(0, 1, 2)]
#[secret_result]
pub fun pick(a: ^i64, b: ^i64, c: ^i1) i64 {
    val r: ^i64 = select(c, a, b);
    ret(r);
}

#[export]
pub fun main() i64 {
    val t: i64 = call total(?weights, 3);
    val old: i64 = atomic.add[order: seq_cst](?counter, 1);
    ret(t);
}
```

## The grammar

The grammar below is the single statement of the text form. `mirl.ir.text.parse` reads every construct of it, and `mirl.ir.text.item.print` writes nothing outside it.

```text
grammar

the grammar is ebnf: `{ x }` repeats x zero or more times, `[ x ]` takes it
at most once, `|` separates alternatives and a quoted literal is spelled as
written.

tokens

  ident    = ( letter | "_" ) { letter | digit | "_" } ;
  path     = ident { "." ident } ;
  uint     = digit { digit | "_" } | "0x" hexdigit { hexdigit | "_" } ;  ; `_` only groups digits
  string   = '"' { char | escape } '"' ;
  char     = any byte from 0x20 to 0x7e but '"' and "\" ;
  escape   = "\\" | '\"' | "\x" hexdigit hexdigit ;
  name     = path | string ;

  letter is a-z or A-Z, digit is 0-9 and hexdigit is 0-9, a-f or A-F. a
  `.` joins idents only with no space around it. spaces, tabs, carriage
  returns and newlines between tokens are skipped, and `#` starts a comment
  that runs to the end of its line, but `#[`, which opens a decorator. the
  other tokens are = , : ; ( ) { } [ ] + - ? ^ :: and #[ .

names

  a function or global is named by its symbol name, a path when the name
  is one and a string otherwise. a value, a block, a debug entry, a type
  and a member are named by an ident. the five are named apart, so a value
  and a block of one name are two names, as are a type and a symbol, and a
  value is read as a value wherever an operand stands.

  a value or block prints by the name the module gives it, unique within
  its function: values in the order they are first printed and blocks in
  body order. one takes its own name when nothing named before it took that
  name, and otherwise its name, `_` and the least number from 1 that makes
  it unique, so a second `x` prints `x_1`. one with no name takes `_` and
  the least number not taken, counting on from the last number taken that
  way, so unnamed values print `_0`, `_1` ... and unnamed blocks the same.
  a value never prints by the name of a symbol of its module, so a callee
  written bare is never a value and a symbol. a name that is no ident is
  printed as one: each byte that is not a letter, digit or `_` becomes `_`,
  and a name that starts with a digit takes a leading `_`. debug entries
  print by kind and position: `f` files, `l` locations, `s` scopes, `t` debug
  types and `v` variables, as `f0`, `l3`. a structure or union type prints
  by its own name, or `T` and a number when it has none, and a member by its
  own name, or `_` and its position.

module

  module      = version target [ language ] { item } ;
  file        = target [ language ] { item } ;
  items       = { item } ;
  version     = "mirl" string ";" ;
  target      = "target" "{" field { "," field } "}" ";" ;
  field       = ident ":" string | "ext" ":" "[" [ string { "," string } ] "]" ;
  language    = "language" "{" "name" ":" string "," "code" ":" uint "}" ";" ;
  item        = typedef | debug | global | function | stated ;

  `parse` reads a module, `parse_body` a file and `parse_into` items. the
  target states every part of the target's tuple, each once and in any
  order, by the keys mach.toml spells a target with: `arch` the
  architecture, `sys` the system, `env` the environment (`none` for a system
  run under none), `abi` the member of the architecture's convention axis and
  `isa` the instruction set every machine of the target has, as masc spells
  the selection. a reader refuses an empty part, a missing one and one it
  does not know. `ext`, which may be left out, lists the extensions the
  build adds over `isa`, each as masc spells it, as mach.toml's `ext` and
  mirl's `--ext` add them, and the printer writes it only when the build
  adds one. a compile opens its basis with them and refuses a module whose
  extensions are not the ones its build was opened with, so a text names
  what its build compiled. `-t` states a target in place of the module's,
  with the extensions `--ext` adds. the language statement spells the source language's name
  and its DW_LANG code: a pair one of mirl's rows in `mirl.ir.language`
  states is that row, any other the module holds as a row of its own, and a
  name of one of mirl's rows with another code is refused. the version is
  the first statement, and a reader refuses a version other than its own,
  and refuses one in a file. a reader takes items in any order, and a name
  may be used before what it names is declared. a name nothing declares is
  refused, naming it. the printer writes the types first, then the debug
  table, the globals and the functions, a blank line before each function.

types

  type        = integer | float | pointer | vector | array | named
              | signature | handle ;
  integer     = ident ;                ; `i` and a legal width: i1 i8 ... i512
  float       = ident ;                ; a number format row's word: f16 f32 f64 bf16
  pointer     = "ptr" [ "[" uint "]" ] ;               ; its address space, 0 when left out
  vector      = "vec" "[" uint "," type "]" ;          ; lanes, lane type
  array       = "[" uint [ "," "stride" uint ] "]" type ;  ; count, stated stride, element type
              | "[" [ "stride" uint ] "]" type ;          ; a run-time array, stated stride, element type
  named       = ident ;                ; a structure or union a typedef declares
  signature   = "fun" [ "[" name "]" ] "(" [ param { "," param } ] ")" [ results ] ;
  param       = type [ "sext" | "zext" ] ;
  results     = param | "(" param { "," param } ")" ;
  handle      = "handle" "[" name { "," ( uint | [ "signed" ] type ) } "]" ;  ; the target's kind, then its operands

  typedef     = ( "rec" | "uni" ) ident [ "packed" ] [ "align" uint ] "{" { member } "}" ;
  member      = ident ":" type [ "at" uint ] ";" ;

  f16, f32, f64 and bf16 are the binary16, binary32, binary64 and bfloat16
  number formats, and any other format is spelled by its row's word. a structure and a
  union are declared once by a typedef and named by it everywhere else. a
  structure states every member's byte offset with `at`, or none and leaves
  them to the data layout, and a union states none. `packed` places a
  structure's members with no padding and aligns either aggregate at one,
  and `align` states a power of two its alignment is raised to, so an opaque
  type of a size and an alignment is a `rec` of one byte array at that
  alignment. a text that states neither reads and prints as before. two typedefs of one
  structure are refused, since a type is its structure. an array with
  `stride` states the bytes from one element to the next, and one with no
  count is a run-time array, `[]i32` or `[stride 8]i32`. a signature's
  bracketed name is its calling convention, mink's psabi row of the
  target's architecture by its name, or that, a dot and a role's word, a
  bridge's (`arm64ec.x64`) or mach's own (`sysv64.mach`), refused when it
  names no such row, none when left out, and it has
  no results when it states none. a parameter or result may state how an
  integer is extended, `sext` or `zext`, and it is part of the type:
  `fun(i8 sext)` and `fun(i8)` are different types. a last `...` among the
  parameters makes the signature variadic, `fun(ptr, ...) i32`, as an
  external function's own list does, `ext fun printf(ptr, ...) i32;`, and it
  is part of the type too. the verifier refuses a variadic function with a
  body.

literals

  literal     = number | "-" number | "zero" | aggregate | bytes | address | spec ;
  number      = uint ;
  aggregate   = [ type ] "{" [ literal { "," literal } ] "}" ;
  bytes       = [ type ] string ;
  address     = "?" name [ "-" "?" name ] [ ( "+" | "-" ) uint ] ;
  spec        = "spec" "(" uint "," [ "-" ] uint ")" ;
  typed       = literal [ "::" type ] ;

  a literal has the type the place it stands in gives it, and states one
  with `::` where the place gives none. the places that give one are an
  operand a row's rules tie to the type of another operand or of an
  immediate, an argument of a direct call, a returned value, a branch
  argument, an aggregate's member, a global's initial value and a step of a
  binding record, and the printer writes `::` everywhere else. an aggregate
  literal written with its type, as `Weight{1, 10}` or `[2]i8{1, 2}`, states
  it so.

  a number of an integer type is its bits read unsigned, and a number of a
  float type is the bits of its encoding, never a decimal value, and a number
  of a pointer type is a fixed address, its one 64-bit word, which the printer
  writes in hex, as `0x4000_0000::ptr`. `-` gives
  the two's complement of those bits at the type's width. the printer writes
  an integer of at most 64 bits in decimal, negative when its top bit is set
  and it is wider than one bit, and any other number in hex. `zero` is every
  bit zero. braces hold an aggregate's members, elements or lanes in order.
  `?` and a symbol is the address of a function or global plus a byte
  offset, of a pointer type, `ptr` when nothing states another.
  `?a - ?b` is the difference of two symbols' addresses, plus the offset. `spec` is a
  specialization constant of an integer or float type: its id, at most 32
  bits, and its default.

decorators

  decorator   = "#[" path [ "(" [ argument { "," argument } ] ")" ] "]" ;
  argument    = uint | string | name | type | literal | "[" [ argument { "," argument } ] "]"
              | ident ":" argument ;

  a decorator states one fact of the item or instruction after it. the
  printer writes each on a line of its own, at the indent of what it marks,
  directly above it, and a reader, which skips newlines as it skips spaces,
  takes them in any layout. the decorators below are mirl's. any other
  path with a `.` in it is an attribute record of a target family: its first
  ident is the family, the rest its name, and its one argument the datum, a
  number, a list of numbers or a string: `#[spirv.execution_mode(17)]`.

  #[export]                 a shared image exports the symbol by its name
  #[weak] #[unique]         its binding, which `pub` states global and no
                            word states local
  #[replaceable]            a definition elsewhere may stand for this one at
                            link time, as distinct from an instance, whose
                            definitions are all equivalent (see ir.md 1). the
                            verifier takes it on a `weak` symbol alone
  #[merged(number)]         a merged definition of this identity, every
                            object needing it holding a copy and the link
                            keeping one (see ir.md 1). the verifier takes it
                            on a defined global function alone
  #[naming(name)]           which code may name the symbol: program, only
                            units its front end made, or unit, only its own
                            unit and its offer's pieces. foreign, any code,
                            when left out (see ir.md 1). written before its
                            visibility
  #[visibility(name)]       its visibility, by the name of mink's row:
                            protected, hidden, internal. default when left out
  #[extensions(string, ...)] the extensions a function's code may use past
                            the build's, each by the name the target's
                            instruction set gives it, written after its
                            visibility and only when it names one
  #[align(n)]               a global's alignment, or a function's entry's
  #[section(string, name)]  a global's or a function's section, its name and
                            its kind by the name of mink's section kind row
  #[tls(model)]             a global is thread-local under the model:
                            general_dynamic, local_dynamic, initial_exec,
                            local_exec
  #[debug(name)]            the debug variable a global is, by its name in
                            the debug table, a variable with no parameter
  #[literal]                a global holds the bytes of a value its source
                            writes in place, as a string, which emission
                            places at exactly its alignment, and which may
                            share its address with an equal one (see ir.md 1)
  #[secret([o, n], ...)]    the byte ranges of a global that are secret, each
                            its offset and length, at least one, ascending and
                            none overlapping or touching the one before it
  #[constant_time(mode)]    the function must run in time independent of its
                            secret values, `soft` or `hard` (see ir.md 7.1)
  #[init(n)]                the image's loader runs the function at load, at
                            priority n, a lower one first
  #[secret_parameters(...)] the parameters of a function whose declaration
                            states them secret, each its position, alone for
                            one secret whole or followed by `[o, n]` ranges
                            for one secret in part, no position twice and
                            none past the signature (see ir.md 7.1)
  #[secret_result]          the result of a function whose declaration states
  #[secret_result([o, n], ...)]
                            it secret, bare for one secret whole or with the
                            byte ranges of one secret in part, and only on a
                            signature with a result (see ir.md 7.1)
  #[result_follows]         the result of a function holds a secret only where
                            an argument does: formed from its arguments alone,
                            touching no memory and calling nothing (see ir.md
                            7.1)
  #[public_pointers(i, ...)] the parameters a function's declaration states
                            are pointers to storage holding no secret, each
                            its position, ascending and none past the
                            signature (see ir.md 7.1)
  #[effects(words)]         what a call of a function does beyond its own
                            frame: `none`, or each of `reads`, `writes`,
                            `traps` and `ends` it may do, in that order (see
                            ir.md 6.8)
  #[pure]                   a call of a function reads and writes no memory
                            past its frame, and traps or ends alike for the
                            same arguments (see ir.md 6.8)
  #[relax(names)]           the float relaxations a function's body permits
                            beyond the build's (see target.md)
  #[inline(mode)]           whether a call of a function is expanded in
                            place: `always` or `never`, nothing for the
                            inliner's own rule (see ir.md 6.8)
  #[vectorise(mode)]        a function's loops are never vectorised, `never`,
                            or each innermost one must be, `require`; no call
                            of it is expanded, and none into a `never` one
                            (see ir.md 6.8)
  #[branching]              a function's branches are never if-converted, and
                            no call of it is expanded (see ir.md 6.8)
  #[cold]                   a call of a function is rare: its callers' blocks
                            that lead only to it are laid out last, its code
                            follows the module's other functions, and no call
                            of it is expanded unless it states `always`, on a
                            definition or a declaration (see ir.md 6.8)
  #[available]              a function's body is a copy of the one
                            definition another module holds, read by the
                            inliner alone and dropped before any later pass
                            (see ir.md 6.8)
  #[convention(name)]       the calling convention of a function's signature,
                            the default when left out
  #[placed(type, places)]   the abi legalisation has put the body in pieces:
                            the signature the function keeps, then one place
                            per entry parameter. a module given to a
                            compilation holds none (see ir.md, rule 27)
  #[stated(label)]          the declaration a call that reaches its callee
                            through a value states that callee keeps, by the
                            label of its `stated` item (see stated
                            declarations)
  #[volatile] #[coherent]   an instruction's flags
  #[kept] #[bounded]
  #[checked]
  #[ascending]
  #[descending]
  #[public]                 a load or an atomic access states the memory it
                            reads public, where its results do not state it
                            secret, a store the memory it writes public, and a
                            copy both the memory it reads and the memory it
                            writes public (see ir.md 7)
  #[public([o, n], ...)]    an alloca states public the bytes of its slot from
                            each offset o for n bytes, the bytes the type of
                            what it holds lays out as public, ascending and
                            none touching another, or `#[public()]` for none,
                            the type secret in every byte (see ir.md 7)
  #[secret]                 an instruction's metadata states its results
                            secret where its row's secrecy does not, or it has
                            none
  #[within(offset, length)] a load or store states the frame extent it
                            reaches: that range of the slot of the alloca its
                            address is formed from (see ir.md 5)

  `coherent` marks a load, store, copy or fill whose access is not private
  to the agent that makes it, and orders nothing (see the specification's
  memory section). `kept` marks a store or a fill whose write no pass may
  take away (see the specification's memory section). `bounded` marks a shift whose count is
  below its operand's width. `checked` marks a division whose zero divisor,
  signed overflow and quotient that does not fit are tested before it.
  `ascending` and `descending` mark a copy that may run from its lowest
  byte up or from its highest down and still give its destination the
  bytes its source held before it.
  `public` and a secret result are how an access states its secrecy, and one
  with neither is unstated. a reader refuses a decorator mirl does not know
  on an item it does not apply to.

stated declarations

  stated      = { decorator } "stated" ident name ":" signature ";" ;

  a `stated` item is a declaration a call through a value trusts its callee
  to keep, as a function's declaration is: a label, the spelling a refusal
  calls it by, which names no symbol, and its signature. it takes the
  decorators a call reads of its callee, `constant_time`, `secret_parameters`,
  `secret_result`, `result_follows`, `public_pointers` and the promises, and
  refuses every other. a call names it with `#[stated(label)]`. a label means
  nothing beyond the text, and the printer writes `d` and the declaration's
  position.

globals

  global      = { decorator } [ "pub" ] ( "val" | "var" ) name ":" [ "^" ] type "=" typed ";"
              | { decorator } "ext" ( "val" | "var" ) name ":" [ "^" ] type ";" ;

  `val` states that the program never writes the global and `var` that it
  may. `ext` declares a global another module defines, which has no initial
  value, so its binding is one other objects may refer to: global, or weak
  or unique by its decorator. `^` states the whole global secret, and
  `#[secret]` the byte ranges of it that are, never both. its initial value
  is public, as every constant is.

functions

  function    = { decorator } [ "pub" ] "fun" name "(" [ entry { "," entry } ] ")"
                [ results ] "{" { line } "}"
              | { decorator } "ext" "fun" name "(" [ param { "," param } ] ")" [ results ] ";" ;
  entry       = ident ":" [ "^" ] param ;
  line        = label | binding | instruction ;
  label       = ident [ "(" entry { "," entry } ")" ] ":" ;
  binding     = "bind" ident [ "[" uint "," uint "]" ] "=" ( step | "unavailable" ) ";" ;
  step        = path [ "[" type "]" ] "(" step [ "," typed ] ")" | operand ;
  instruction = { decorator } [ "val" results_of "=" ] operation ";" ;
  results_of  = result | "(" result { "," result } ")" ;
  result      = ident ":" [ "^" ] type ;
  operation   = path [ "[" [ immediate { "," immediate } ] "]" ] [ callee ]
                [ "(" [ operand { "," operand } ] ")" ] [ target { "," target } ]
                [ "at" ident ] [ "in" ident ] [ "holds" "[" [ ident { "," ident } ] "]" [ "[" uint "," uint "]" ] ] ;
  callee      = name ;
  operand     = ident | typed ;
  immediate   = [ ident ":" ] spelled ;
  target      = [ uint ":" ] ident [ "(" [ operand { "," operand } ] ")" ] ;

  a callee written as one of the words a literal starts with would read as
  a literal, so a symbol spelled `zero`, `unspecified` or `spec` is written
  as a string wherever it is referred to, and no value or type prints by one
  of them.

  a function with a body is defined here, and an `ext` one is declared here
  and defined by another module. its signature is mach's: the entry
  parameters with their types, then its results. its body starts in its
  entry block, whose parameters are the function's, and every other block
  starts at its label. a `^` marks a value secret. no edge leads to the
  entry block, which only the call enters, so the printer writes no label for
  it, a reader refuses a branch to it and the verifier refuses an edge to it.

  a binding is a value binding record: from its point on, the variable is
  the operand, read through each step, innermost first. a step is a salvage
  step row's name, then the type it gives for a row that takes one, or its
  constant for a row that takes one: `bind v0 = ext.s[i64](add(x, 4));`.
  the bracketed pair is the piece of the variable the record gives, the
  offset of its lowest bit and its size, the whole variable when left out.
  `unavailable` gives the variable no value from the point on. a record
  stands just before the instruction after it, or at its block's end when
  none follows, so the records after a block's label stand at its entry,
  and records print in the order they stand.

  an operation is spelled from its opcode's row alone. its path is the row's
  name. the brackets hold one immediate per slot of the row, in order: the
  first bare where it holds a type, a function, an assembly block or a
  target op, and every other led by its slot's name. a slot whose value is
  the one the text leaves out is left out, and an empty bracket is left out
  with it. the text leaves out an alignment that is the byte size of the
  type accessed when that type is an integer, a float or a vector of either
  and the size is a power of two, a named count of `all`, a signature a
  direct call's callee states, and a case list, which its targets write. an
  operand whose role is `callee` is written before the parentheses, bare
  when it is a function of the module and as its value otherwise. the
  parentheses hold the other operands in order, the fixed ones then the
  tail, and are left out when there are none and the operation has
  targets. then come the targets in order, each with its arguments, and a
  target after the first of an operation with a case list leads with its
  case value. results are typed, and a reader refuses a type other than the
  one the row derives. after the operation come its location, its debug
  scope and the debug bindings whose storage its result addresses, each left
  out when empty. a bracketed pair after the bindings is the piece of each
  variable the storage holds, as a binding record's is, the whole variable
  when left out: `alloca[i64]() holds [v0][64, 64]` is the second word of `v0`.

  how an immediate is spelled follows what it holds:

  spelled     = type | uint | ordering | "all" | "[" [ uint { "," uint } ] "]"
              | places | name | ident | block | op ;
  ordering    = "relaxed" | "acquire" | "release" | "acq_rel" | "seq_cst" ;
  places      = "[" [ place { "," place } ] "]" ;
  place       = "{" location "," scale "," fill "}" ;
  location    = "reg" "(" uint "," uint ")" | "stack" "(" uint [ "," "scaled" uint ] ")"
              | "operand" "(" uint ")" ;
  scale       = "fixed" | "scaled" "(" uint ")" ;
  fill        = "exact" | "undefined" | "boxed"
              | ( "sign" | "zero" | "declared" ) "(" uint ")" ;
  block       = string "{" [ bound { "," bound } ] "}" [ "reads" ] [ "writes" ]
                [ "under" string ] ;
  bound       = ident ":" ( "in" | "out" | "inout" | "none" ) constraint type
                [ "points" "(" ( "public" | "secret" ) ")" ] ;
  constraint  = "reg" "(" uint ")" | "mem"
              | "imm" "(" uint "," ( "signed" | "unsigned" ) [ "," "symbolic" ] ")" ;
  op          = "op" "(" string "," string "," "[" [ type { "," type } ] "]"
                { "," ( "reads" | "writes" ) } ")" ;

  a member index is the name its aggregate's typedef gives the member, which
  is `_` and its position for a member with no name of its own, and a reader
  also takes `_` and the position for a type no typedef of the text writes. a function is its
  symbol. a place is where its piece travels, how its size scales and how
  the place is filled past the piece: a register place is masc's class and
  number, a stack place a byte offset in the argument area and an operand
  place a position in the target's own call form.

  an inline assembly item is the `asm` operation, whose block is the
  block's text in the set's source dialect, its operands in order, each its
  name, role, constraint and the type of the value it binds, then, for
  memory holding a pointer, `points` and what the pointer's type states of
  the storage it reaches, `public` or `secret`, and `reads`
  and `writes` where it declares it touches memory beyond its memory
  operands, and `under` with the selection it states, in the set's own
  spelling, where it states one. a class is masc's handle of a class of the
  set's register file. the item's operands are the values the block binds:
  `val d: i64 = asm["addi {d}, {a}, {k}" {d: out reg(0) i64, a: in reg(0) i64, k: in imm(12, signed) i64}](x, 7::i64);`
  and `val d: i64 = asm["andn {d}, {a}, {b}" {d: out reg(0) i64, a: in reg(0) i64, b: in reg(0) i64} under "rv64i_zbb"](x, y);`.

  a target op is the `target.op` operation, or `target.op.memory` where it
  touches memory, whose op is the instruction set as its target's catalog
  names it, the op as the set names it, the types of its results, and
  `reads` and `writes` where it declares it touches memory. the item's
  operands are the op's own:
  `val r: f32 = target.op[op("GLSL.std.450", "Sqrt", [f32])](x);`.

debug table

  debug       = "debug" "{" [ directory ] { entry_of } "}" ;
  directory   = "directory" "=" string ";" ;
  entry_of    = "file" ident "=" string ";"
              | "loc" ident "=" ident ":" uint ":" uint ";"
              | "block" ident "=" "at" ident [ "in" ident ] [ "from" ident ] ";"
              | "site" ident "=" string [ "at" ident ] [ "in" ident ] ";"
              | "type" ident "=" string string [ "own" ] shape ";"
              | "type" ident "=" string string "outside" ( "structure" | "union" | "tagged" ) "(" type ")" ";"
              | "var" ident "=" string ":" ident "at" ident [ "parameter" uint ]
                [ "in" ident ] [ "from" ident ] ";" ;
  shape       = "base" "(" encoding "," uint ")"
              | ( "structure" | "union" ) "(" type ")" members
              | "tagged" "(" type ")" ( "open" | "discriminant" dmember
                "{" [ case { "," case } ] "}" )
              | "enumeration" ( "open" | "(" ident ")" "{" [ enumerator { "," enumerator } ] "}" )
              | "array" ( "open" | "(" ident "," uint ")" )
              | "pointer" "(" string ")"
              | "function" ( "open" | "(" [ idents ] ")" "(" [ idents ] ")" ) ;
  encoding    = "signed" | "unsigned" | "float" | "boolean" | "character" | "address" ;
  members     = "open" | "{" [ dmember { "," dmember } ] "}" ;
  dmember     = string ":" ident "field" uint ;
  case        = string ":" uint [ "payload" uint dmember ] ;
  enumerator  = string ":" uint ;
  idents      = ident { "," ident } ;

  the directory is the one a relative file path resolves against, the
  producer's compilation directory, and a block that states it opens with it.
  a location is a file, a line and a column. a scope is a
  block, which is the location it opens at, or a site, which is the
  inlined function's symbol name and the location of the call when it
  states one. each is followed by the scope around it, left out for the
  function's own body, and a block by the block it is the copy of. a type is its key, its source name ("" when
  anonymous) and its shape: a structure or union is the ir type it is laid
  out as and its members, each a source name, a debug type and the field of
  the layout it is laid out as, a tagged union its layout, discriminant
  and cases, each case's payload the field of the layout that is its union
  and its member of that union, an enumeration its base type and values, an
  array its element and count, a pointer the key of its pointee and a
  function its parameters and results, and a type may name any type of the
  table, before or after it. `open` is an entry declared and not yet defined.
  `own` marks a type this module describes for every other, and `outside`
  one another module describes, which is its kind and layout alone. a
  variable is its source name, debug type, declaring
  location, its position among the parameters when it is one, the scope it
  is declared in, left out for the function's own body, and the variable
  it is the copy of. the directory is printed first where the table states
  one, then every file, location, scope, type and variable, each in order.
```
