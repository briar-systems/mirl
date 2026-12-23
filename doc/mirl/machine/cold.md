[mirl](../README.md) / [machine](README.md) / **cold**

# mirl.machine.cold

cold code: the blocks of a machine function that run rarely, read from the faults they end in and the calls they
make of functions their declarations state cold (`FunctionData.cold`)

a block is a source when it ends in a fault, which control never comes back from, or holds a call or a tail call of
a cold function. a block is cold when it is a source, when it has successors and every one is cold, so every path
from it reaches a source, or when it has predecessors and every one is cold, so only cold code reaches it. the cold
blocks are the least set those rules close over, so a loop is cold only where a rule makes it so from outside it,
and a loop no source leaves stays hot. the entry is never colder than its function: where the rules make it cold,
every path through the function is cold, so the rules tell no part of it from another, and the cold blocks are
only those that end in a fault, as every function's are.

a call is named by its own operand, a symbol or an address through one, or where the call goes through a register by
the instruction just before it whose relocation transfers control to the symbol it names, as risc-v's auipc of a
call's pair. the facts read only the module's declarations and the function's code, the selected form as much as
the laid out one, so layout (`mirl.machine.layout.order`) and the allocation's block frequency read the one rule.

Source: [`src/machine/cold.mach`](../../../src/machine/cold.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Error`](#error) | `tag` | why the cold blocks were not found |

| Functions | |
| :--- | :--- |
| [`refused_at`](#refused_at) | the instruction a refusal names, of the function read, none for one that names none |
| [`faults`](#faults) | whether instruction `i` of `f` ends in a fault, which control never comes back from |
| [`calls_cold`](#calls_cold) | whether block `b` of `f` holds a call or a tail call of a function `m` declares cold |
| [`source`](#source) | whether block `b` of `f` is a source of cold: it ends in a fault, or it holds a call of a cold function |
| [`close`](#close) | close the marks over the rules: mark each block whose successors or predecessors are all marked |
| [`blocks`](#blocks) | the cold blocks of a function |

---

## Types

### Error

```mach
pub tag Error: u8 {
    alloc:     std.allocator.Error;
    undecided: Undecided;
}
```

why the cold blocks were not found

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `undecided` | `Undecided` | an instruction whose control turns on an operand that names no register |

## Functions

### refused_at

```mach
pub fun refused_at(e: Error) opt[Instruction]
```

the instruction a refusal names, of the function read, none for one that names none

### faults

```mach
pub fun faults(f: *Function, i: Instruction) res[bool, Undecided]
```

whether instruction `i` of `f` ends in a fault, which control never comes back from

### calls_cold

```mach
pub fun calls_cold(m: *Module, f: *Function, b: Block) res[bool, Undecided]
```

whether block `b` of `f` holds a call or a tail call of a function `m` declares cold

| Parameter | |
| :--- | :--- |
| `m` | the module, whose declarations name each function's facts |
| `f` | the function, unchanged |
| `b` | the block |
| **returns** | whether it does, or the instruction whose control is undecided |

### source

```mach
pub fun source(m: *Module, f: *Function, b: Block) res[bool, Undecided]
```

whether block `b` of `f` is a source of cold: it ends in a fault, or it holds a call of a cold function

### close

```mach
pub fun close(a: *std.allocator.Allocator, g: *Graph, marks: *std.collections.vector.Vector[bool]) err[std.allocator.Error]
```

close the marks over the rules: mark each block whose successors or predecessors are all marked

| Parameter | |
| :--- | :--- |
| `a` | the allocator the walk's own storage takes |
| `g` | the function's graph, its nodes the blocks of `marks` |
| `marks` | per block, whether it is a source, left whether it is cold |

### blocks

```mach
pub fun blocks(a: *std.allocator.Allocator, m: *Module, f: *Function, g: *Graph) res[std.collections.vector.Vector[bool], Error]
```

the cold blocks of a function

| Parameter | |
| :--- | :--- |
| `a` | the allocator the result takes |
| `m` | the module, whose declarations name each function's facts |
| `f` | the function, unchanged |
| `g` | its graph, one node per block of `f`, a block no edge names standing alone |
| **returns** | per block, whether it is cold, or why it was not found |

