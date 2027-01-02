[mirl](../README.md) / [transform](README.md) / **emit**

# mirl.transform.emit

emit replacement instructions with the original source and value metadata

a pass that rewrites instructions one by one opens a rewriting (`open`), which holds the site and the storage a
rewrite takes, and walks the function with `each`, which asks the pass's step of every instruction and reads what it
made of the block. a pass with another order of its own walks itself and gives the storage back with `clear`.

Source: [`src/transform/emit.mach`](../../../src/transform/emit.mach)

Uses types from [`mirl.build.builder`](../build/builder.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Site`](#site) | `rec` | one function being rewritten |
| [`Lane`](#lane) | `rec` | the integer a type is, or the lane of a vector of integers |
| [`Rewriting`](#rewriting) | `rec` | one function being rewritten instruction by instruction, made in place, as the site points at the storage |
| [`Made`](#made) | `tag` | what a rewrite made of an instruction and its block |
| [`Past`](#past) | `rec` | an address and the bytes another address lies past it |

| Functions | |
| :--- | :--- |
| [`init`](#init) | a site over a function |
| [`dnit`](#dnit) | give back the storage of a site's word constants |
| [`open`](#open) | open a rewriting of function `f`, of body `b` |
| [`close`](#close) | give back a rewriting's storage |
| [`clear`](#clear) | give back what the rewrites so far took of the scratch storage, before the next one |
| [`reread`](#reread) | stand the site on its function's body again, once the module took functions and may have moved every body |
| [`rewritten`](#rewritten) | the answer of a step that rewrote its instruction in its block, or was refused |
| [`each`](#each) | ask a step of every instruction the function holds, block by block, the scratch storage given back before each |
| [`lane_of`](#lane_of) | the integer lane of a type, none for any type that is neither an integer nor a vector of integers |
| [`past`](#past-1) | the address `address` is a `ptr.add` of a constant past, and how far, the constant read as signed at its own width, none where it is no such sum |
| [`known`](#known) | the value of a constant integer that fits a word, none for any other value |
| [`known_in`](#known_in) | the value of a constant integer of a body that fits a word, none for any other value |
| [`signed_in`](#signed_in) | the signed value of a constant integer of a body that fits a signed 64-bit word, sign-extended from its integer type's width, none for any other value |
| [`encoding_in`](#encoding_in) | the bits of a constant integer or float of a body that fit a word, a float's its encoding in its format, none for any other value |
| [`constant_of`](#constant_of) | the data of a constant, none for any other value |
| [`constant`](#constant) | the constant of an integer type, or a vector of one, holding x in every lane |
| [`numbered`](#numbered) | the constant of a vector of integers whose lane k holds k |
| [`word_constant`](#word_constant) | the constant of a scalar integer type holding x, one value for the site however often it is asked, as an address offset is |
| [`signed_constant`](#signed_constant) | the constant of an integer type of 64 bits or fewer whose value is `x`, read as signed (`word_constant`) |
| [`float_constant`](#float_constant) | the constant of a float type whose encoding is x, in every lane of a vector |
| [`begin`](#begin) | start a rewrite of origin, a placed instruction: what is made goes ahead of it, in order |
| [`operand`](#operand) | start a rewrite of operand x of origin, a placed instruction: what is made goes ahead of it, in order, and is as secret as x |
| [`flags`](#flags) | the flags of what is made next |
| [`access_flags`](#access_flags) | the flags of a piece of an access, which states what the access it stands for does: its volatility, coherence, keeping and whether it is public, and nothing its opcode alone takes |
| [`read_flags`](#read_flags) | the flags of a read made for an access, which states what the access it stands for does and, writing nothing, is never kept |
| [`secret`](#secret) | whether what is made next is marked secret |
| [`end`](#end) | make the next instruction, and every one after it, in the slot of origin, in place of it |
| [`binary`](#binary) | make an operation of two operands |
| [`ternary`](#ternary) | make an operation of three operands |
| [`emit`](#emit) | make an instruction of any operands and immediates, whose results are read with `result` |
| [`result`](#result) | the result at a position of an instruction made |
| [`parameter`](#parameter) | the parameter of a block at a position |
| [`unary`](#unary) | make an operation of one operand |
| [`splat`](#splat) | make the splat of a scalar in every lane of a vector type (`builder.splat`) |
| [`convert`](#convert) | make a conversion of one operand to a type |
| [`done`](#done) | the end of a rewrite: ok, or the first call the builder refused |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BOUNDED` | `Flags` | `Flags{...}` | the flags of a shift whose count is below its operand's width |
| `CHECKED` | `Flags` | `Flags{...}` | the flags of a division whose traps are tested before it |
| `NOTHING` | `res[Made, mirl.pass.refusal.Error]` | `res[Made, refusal.Error].ok{...}` | the answer of a step that leaves its instruction as it stands |

## Types

### Site

```mach
pub rec Site {
    m:       *Module;
    f:       Function;
    b:       *Body;
    scratch: *std.allocator.Allocator;
    bld:     mirl.build.builder.Builder;
    words:   std.collections.map.MapBy[Word, Value];
}
```

one function being rewritten

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `*Module` | the module |
| `f` | `Function` | the function |
| `b` | `*Body` | its body |
| `scratch` | `*std.allocator.Allocator` | storage for the constants one rewrite makes |
| `bld` | `mirl.build.builder.Builder` | the builder |
| `words` | `std.collections.map.MapBy[Word, Value]` | the value of each word constant made through `word_constant` |

### Lane

```mach
pub rec Lane {
    lane:  Type;
    bits:  u32;
    lanes: u32;
}
```

the integer a type is, or the lane of a vector of integers

| Field | Type | |
| :--- | :--- | :--- |
| `lane` | `Type` | the type of one lane, the type itself for a scalar |
| `bits` | `u32` | the width of a lane |
| `lanes` | `u32` | how many lanes, zero for a scalar |

### Rewriting

```mach
pub rec Rewriting {
    site:    Site;
    store:   std.allocator.arena.Arena;
    scratch: std.allocator.Allocator;
}
```

one function being rewritten instruction by instruction, made in place, as the site points at the storage

| Field | Type | |
| :--- | :--- | :--- |
| `site` | `Site` | where the rewrites build |
| `store` | `std.allocator.arena.Arena` | the storage of what one rewrite makes on the way, which `clear` gives back |
| `scratch` | `std.allocator.Allocator` | the allocator over it |

### Made

```mach
pub tag Made: u8 {
    nothing;
    rewritten;
    split;
}
```

what a rewrite made of an instruction and its block

| Case | Payload | |
| :--- | :--- | :--- |
| `nothing` |  | nothing, the function as it was |
| `rewritten` |  | the instruction, whose block still holds what followed it |
| `split` |  | the instruction, and what followed it moved to a block added after the others |

### Past

```mach
pub rec Past {
    base:  Value;
    bytes: u64;
}
```

an address and the bytes another address lies past it

| Field | Type | |
| :--- | :--- | :--- |
| `base` | `Value` | the address |
| `bytes` | `u64` | how many bytes past it, wrapping at 64 bits, so a caller cuts a sum to its pointer's width |

## Functions

### init

```mach
pub fun init(m: *Module, f: Function, b: *Body, scratch: *std.allocator.Allocator) Site
```

a site over a function

### dnit

```mach
pub fun dnit(s: *Site) err[std.allocator.Error]
```

give back the storage of a site's word constants

### open

```mach
pub fun open(r: *Rewriting, m: *Module, f: Function, b: *Body) err[mirl.pass.refusal.Error]
```

open a rewriting of function `f`, of body `b`

| Parameter | |
| :--- | :--- |
| `r` | where it is made, released by `close` |
| `m` | the module |
| `f` | the function |
| `b` | its body |
| **returns** | ok, or why there was no storage, leaving nothing to close |

### close

```mach
pub fun close(r: *Rewriting)
```

give back a rewriting's storage

### clear

```mach
pub fun clear(r: *Rewriting)
```

give back what the rewrites so far took of the scratch storage, before the next one

### reread

```mach
pub fun reread(r: *Rewriting) err[mirl.pass.refusal.Error]
```

stand the site on its function's body again, once the module took functions and may have moved every body

### rewritten

```mach
pub fun rewritten(e: err[mirl.pass.refusal.Error]) res[Made, mirl.pass.refusal.Error]
```

the answer of a step that rewrote its instruction in its block, or was refused

### each

```mach
pub fun each[W](r: *Rewriting, w: *W, step: fun(*W, Block, Instruction) res[Made, mirl.pass.refusal.Error]) res[bool, mirl.pass.refusal.Error]
```

ask a step of every instruction the function holds, block by block, the scratch storage given back before each. what
a step makes ahead of its instruction is not asked of. what followed the instruction of a step that split the block
is, as the block it moved to is reached in turn

| Parameter | |
| :--- | :--- |
| `[W]` | what the step reads and keeps of its own |
| `r` | the rewriting |
| `w` | the step's own |
| `step` | the step, given the block the instruction stands in |
| **returns** | whether some step made anything, or the first refusal |

### lane_of

```mach
pub fun lane_of(m: *Module, ty: Type) res[opt[Lane], mirl.pass.refusal.Error]
```

the integer lane of a type, none for any type that is neither an integer nor
a vector of integers

### past

```mach
pub fun past(s: *Site, address: Value) opt[Past]
```

the address `address` is a `ptr.add` of a constant past, and how far, the constant read as signed at its own width,
none where it is no such sum. a rewrite that adds to `address` adds to the base in its place, so no chain of adds
is made

### known

```mach
pub fun known(s: *Site, x: Value) opt[u64]
```

the value of a constant integer that fits a word, none for any other value

### known_in

```mach
pub fun known_in(m: *Module, b: *Body, x: Value) opt[u64]
```

the value of a constant integer of a body that fits a word, none for any
other value

### signed_in

```mach
pub fun signed_in(m: *Module, b: *Body, x: Value) opt[i64]
```

the signed value of a constant integer of a body that fits a signed 64-bit
word, sign-extended from its integer type's width, none for any other value

### encoding_in

```mach
pub fun encoding_in(m: *Module, b: *Body, x: Value) opt[u64]
```

the bits of a constant integer or float of a body that fit a word, a float's
its encoding in its format, none for any other value

### constant_of

```mach
pub fun constant_of(m: *Module, b: *Body, x: Value) opt[ConstantData]
```

the data of a constant, none for any other value

### constant

```mach
pub fun constant(s: *Site, ty: Type, x: Wide) res[Value, mirl.pass.refusal.Error]
```

the constant of an integer type, or a vector of one, holding x in every lane

### numbered

```mach
pub fun numbered(s: *Site, ty: Type) res[Value, mirl.pass.refusal.Error]
```

the constant of a vector of integers whose lane k holds k

### word_constant

```mach
pub fun word_constant(s: *Site, ty: Type, x: u64) res[Value, mirl.pass.refusal.Error]
```

the constant of a scalar integer type holding x, one value for the site
however often it is asked, as an address offset is

### signed_constant

```mach
pub fun signed_constant(s: *Site, ty: Type, x: i64) res[Value, mirl.pass.refusal.Error]
```

the constant of an integer type of 64 bits or fewer whose value is `x`, read as signed (`word_constant`)

### float_constant

```mach
pub fun float_constant(s: *Site, ty: Type, x: Wide) res[Value, mirl.pass.refusal.Error]
```

the constant of a float type whose encoding is x, in every lane of a vector

### begin

```mach
pub fun begin(s: *Site, origin: Instruction)
```

start a rewrite of origin, a placed instruction: what is made goes ahead of
it, in order

### operand

```mach
pub fun operand(s: *Site, origin: Instruction, x: Value)
```

start a rewrite of operand x of origin, a placed instruction: what is made
goes ahead of it, in order, and is as secret as x

### flags

```mach
pub fun flags(s: *Site, f: Flags)
```

the flags of what is made next

### access_flags

```mach
pub fun access_flags(f: Flags) Flags
```

the flags of a piece of an access, which states what the access it stands for does: its volatility, coherence, keeping
and whether it is public, and nothing its opcode alone takes

### read_flags

```mach
pub fun read_flags(f: Flags) Flags
```

the flags of a read made for an access, which states what the access it stands for does and, writing nothing, is
never kept

### secret

```mach
pub fun secret(s: *Site, x: bool)
```

whether what is made next is marked secret

### end

```mach
pub fun end(s: *Site, origin: Instruction)
```

make the next instruction, and every one after it, in the slot of origin, in
place of it

### binary

```mach
pub fun binary(s: *Site, code: Opcode, a: Value, b: Value) Value
```

make an operation of two operands

### ternary

```mach
pub fun ternary(s: *Site, code: Opcode, a: Value, b: Value, c: Value) Value
```

make an operation of three operands

### emit

```mach
pub fun emit(s: *Site, code: Opcode, operands: Slice[Value], immediates: Slice[Immediate]) Instruction
```

make an instruction of any operands and immediates, whose results are read
with `result`

### result

```mach
pub fun result(s: *Site, i: Instruction, index: u32) Value
```

the result at a position of an instruction made

### parameter

```mach
pub fun parameter(s: *Site, k: Block, index: u32) Value
```

the parameter of a block at a position. like every value a site answers it is one of the body's even once a call was
refused, which may be the making of its block, so what reads the body by it ends in the refusal (`done`)

### unary

```mach
pub fun unary(s: *Site, code: Opcode, a: Value) Value
```

make an operation of one operand

### splat

```mach
pub fun splat(s: *Site, a: Value, to: Type) Value
```

make the splat of a scalar in every lane of a vector type (`builder.splat`)

### convert

```mach
pub fun convert(s: *Site, code: Opcode, a: Value, to: Type) Value
```

make a conversion of one operand to a type

### done

```mach
pub fun done(s: *Site) err[mirl.pass.refusal.Error]
```

the end of a rewrite: ok, or the first call the builder refused

