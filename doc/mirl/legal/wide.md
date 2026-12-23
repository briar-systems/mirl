[mirl](../README.md) / [legal](README.md) / **wide**

# mirl.legal.wide

wide integers split into words of the widest width the target computes at

every integer width is legal in the ir on every target. one wider than the
widest width the target's arithmetic runs at is held as words of that width,
low word first, and every operation on it is rewritten over the words by one
algorithm for every width and every word width: a 512 bit integer over 32 bit
words takes the path a 128 bit integer over 64 bit words takes. the width is
read from the target's declarations alone.

- a sum carries and a difference borrows from word to word, and a negation
  is a difference from zero.
- and, or, xor and not apply to each word.
- a shift by a constant moves whole words and then bits across them, and one
  by a value does the same through selects on the bits of its count. a count
  of the width or more gives zero or the sign fill, as the ir states.
- a comparison decides on the top word, read as its opcode reads it, and
  falls to the words below, read as unsigned, only where those are equal.
  equality and inequality read whether every word is equal.
- a product sums the low and high words of the product of every pair of
  words, the high word written as the ir's high multiply of two words, which
  the target's multiply forms select or the multiply forms legalisation
  builds. a high multiply of wide operands is the upper words of the whole
  product, less each operand read as signed where the other is negative. the
  pattern of a high multiply a front end writes over words is the multiply
  forms' and is left as it stands.
- the counts count word by word, and a byte swap swaps the words and the
  bytes of each. the overflow forms read the carry, the borrow, the signs or
  the high half of the whole product.
- an extension adds zero words or words of the sign fill, a truncation keeps
  the low words, and a select chooses each word.
- a load or store is one access per word, at the word's offset by the
  target's byte order, each carrying the access's flags, so a kept store
  stays kept in every word. where memory cannot be reinterpreted, a wide
  integer is held in memory as an array of its words, low word first, and
  each access reaches its word as that array's element. a block's parameter is one parameter per word,
  and every edge into it passes the words of its argument.
- a reinterpretation as a vector whose lanes fill words whole takes each
  lane from its bits, lane 0 from the low bits, and one back puts each lane
  in its place. one of a held float wider than a word, which no register holds
  beside its words, goes through a stack slot of the float: the float is
  stored and its words loaded, or the words stored and the float loaded,
  each word at its offset by the target's byte order. the slot is the
  rewrite's own: it is unmarked, a store to it is secret where the value it
  writes is, and a load from it is secret where what was stored there is.
- a constant is its words.
- a compare and exchange of two words, on a target that states the compare
  and swap of two words (`capability.Paired`) and a build meeting its
  condition, is one `atomic.cmpxchg.words` of the address, the expected words
  and the desired words, giving the words found and whether they were the
  expected ones, with the orderings it stated. it stays one atomic access.
- a vector of wide lanes a unit holds whole stays whole, its lanewise
  operations the unit's. a splat, an extract, an insert or a reduction that
  moves a lane between it and the general registers is its words form
  (`opcode.table.words_of`), which reads or gives the lane's words, low word
  first.

an i1 a store writes is stored as the integer of its size in the data
layout, 0 or 1, through an address that can be reinterpreted. an i1 a load
reads stays a load of an i1, the byte the ir holds to 0 or 1, which every
register table loads extended through the whole register, so its zero
extension is the load as it stands (`mirl.machine.select.match.clean`).

the words are made by the builder in front of the instruction they split, so
they read as it does: its location, its scope and its secrecy, and every word
of a secret value is secret. nothing made branches or reads a value to decide
anything, so the pass keeps constant time. a variable bound to no more than
the low word of a split value reads it from the low word, one bound through an
extension reads what was extended, and one bound to more than a word, which no
one record can read from two words, is unavailable.

a copy or fill whose length is wider than a pointer takes the low word of
its length where a range fact bounds the length within the pointer's reach.

it refuses each of these by its own reason:
- a wide value at a function's entry, a call or a return, which the abi
  legalisation places in register pieces before this pass runs
- a wide division, remainder or conversion to or from a float, which the
  helpers legalisation calls a helper for first
- a vector of wide lanes no unit holds whole, and a build of a held one other
  than a splat or a move with no words form
- a wide copy, fill or float reinterpretation through a logical address
- a wide atomic, which is never split, since its words would not be atomic
  together. a compare and exchange of two words on a target that swaps them is
  refused as unmade, by the target's own reason and condition, where the build
  lacks what that needs
- a copy or fill whose wide length no range fact bounds
- a reinterpretation between a wide integer and a float the build holds no
  unit for
- a multi-way branch on a wide selector and an aggregate member of a wide
  integer, which the passes ahead of this one take apart

Source: [`src/legal/wide.mach`](../../../src/legal/wide.mach)

Uses types from [`mirl.ir.type.table`](../ir/type/table.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Type | | |
| :--- | :--- | :--- |
| [`Lanes`](#lanes) | `rec` | a reinterpretation between a wide integer and a vector whose lanes fill words whole |
| [`Unpaired`](#unpaired) | `rec` | why a build cannot make an atomic of two words or wider: what it is and what the build lacks, and the condition under which the target would make it, `requirement.NO_ALTERNATIVES` where it makes it under none |
| [`Form`](#form) | `tag` | how an instruction is split |
| [`Copied`](#copied) | `rec` | what one instruction is, copied before the body grows under it |

| Functions | |
| :--- | :--- |
| [`word_of`](#word_of) | the width of the words the pass splits an integer wider than it into: the widest the target's arithmetic runs at, the widest integer where it states none |
| [`unpaired`](#unpaired-1) | why a build cannot make a compare and exchange of two words, none where it swaps them: the target states no such swap, or the build does not meet its condition |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIDE` | `Pass` | `Pass{...}` | the pass: it adds and removes instructions and block parameters and never touches an edge's target or a block |

## Types

### Lanes

```mach
pub rec Lanes {
    into:   bool;
    vector: mirl.ir.type.table.Vector;
    bits:   u32;
}
```

a reinterpretation between a wide integer and a vector whose lanes fill
words whole

| Field | Type | |
| :--- | :--- | :--- |
| `into` | `bool` | the vector is the result, not the operand |
| `vector` | `mirl.ir.type.table.Vector` | the vector's lanes |
| `bits` | `u32` | the bits of one lane |

### Unpaired

```mach
pub rec Unpaired {
    reason: str;
    needs:  masc.core.requirement.Requirement;
}
```

why a build cannot make an atomic of two words or wider: what it is and what
the build lacks, and the condition under which the target would make it,
`requirement.NO_ALTERNATIVES` where it makes it under none

### Form

```mach
pub tag Form: u8 {
    none;
    refused: str;
    defect:  str;
    unmade:  Unpaired;
    unbound: View;
    sum;
    difference;
    product;
    negate;
    complement;
    logic:   Logic;
    shift:   Way;
    compare: Compare;
    select;
    extend: bool;
    truncate;
    population;
    leading;
    trailing;
    swap;
    checked_sum:        bool;
    checked_difference: bool;
    checked_product:    bool;
    high:               Reading;
    declassify;
    load;
    store;
    offset;
    address;
    pointer;
    recast;
    paired;
    lanes:   Lanes;
    spilled: bool;
    bit_store;
    length;
    crossing: Opcode;
}
```

how an instruction is split

| Case | Payload | |
| :--- | :--- | :--- |
| `refused` | `str` | a reason the pass cannot split it |
| `defect` | `str` | what it breaks of what the verifier or an earlier pass promised |
| `unmade` | `Unpaired` | an atomic the build cannot make |
| `unbound` | `View` | an inline assembly block, whose operand of this name binds a value wider than a word |
| `crossing` | `Opcode` | a lane move or reduction between a vector a unit holds whole and a lane wider than a word, made as this words form of it |

### Copied

```mach
pub rec Copied {
    code:      Opcode;
    operands:  [4]Value;
    count:     usize;
    results:   [2]Value;
    results_n: usize;
    flags:     Flags;
    immediate: opt[Immediate];
    second:    opt[Immediate];
    align:     u64;
}
```

what one instruction is, copied before the body grows under it

| Field | Type | |
| :--- | :--- | :--- |
| `code` | `Opcode` | its opcode |
| `operands` | `[4]Value` | its fixed operands |
| `count` | `usize` | how many |
| `results` | `[2]Value` | its results |
| `results_n` | `usize` | how many |
| `flags` | `Flags` | its flags |
| `immediate` | `opt[Immediate]` | its first immediate, which a load's type or an access's alignment is |
| `second` | `opt[Immediate]` | its second |
| `align` | `u64` | the alignment it states (`mirl.ir.instruction.alignment`) |

## Functions

### word_of

```mach
pub fun word_of(c: *Capabilities) u32
```

the width of the words the pass splits an integer wider than it into: the
widest the target's arithmetic runs at, the widest integer where it states none

### unpaired

```mach
pub fun unpaired(c: *Context) res[opt[Unpaired], mirl.pass.refusal.Error]
```

why a build cannot make a compare and exchange of two words, none where it swaps
them: the target states no such swap, or the build does not meet its condition

