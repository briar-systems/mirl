[mirl](../README.md) / [ir](README.md) / **instruction**

# mirl.ir.instruction

instructions: an opcode applied to values, immediates and edges

an instruction's typing, effects and secrecy are its opcode's row. the
instruction holds only what differs between instances.

Source: [`src/ir/instruction.mach`](../../../src/ir/instruction.mach)

| Type | | |
| :--- | :--- | :--- |
| [`List`](#list) | `rec` | a list an instruction holds, a run of its body's pools |
| [`Edge`](#edge) | `rec` | an edge an instruction holds |
| [`Branch`](#branch) | `rec` | an edge an instruction is asked for |
| [`Request`](#request) | `rec` | what an instruction is made from, one request record |
| [`Place`](#place) | `tag` | where an instruction stands in its body |
| [`InstructionData`](#instructiondata) | `rec` | one instruction |

| Functions | |
| :--- | :--- |
| [`own`](#own) | an immediate the instruction owns, whose lane, place or case list, block, target op or state spelling is its own copy |
| [`alignment`](#alignment) | the alignment an instruction's row holds as an immediate: the one a load, a store, a copy or a fill states its addresses may assume, or the one an alloca places its slot at |
| [`returned`](#returned) | whether `back`, a placed return, gives the results of `call`, a placed call, as the call leaves them: its operands are the call's results in order, each at the place the call leaves it, which a tail call of the call needs |
| [`dnit`](#dnit) | give back what an instruction's immediates own, its lists going with its body's pools |

---

## Types

### List

```mach
pub rec List[T] {
    data: *T;
    len:  usize;
}
```

a list an instruction holds, a run of its body's pools

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `*T` | its first entry |
| `len` | `usize` | how many entries it has |

### Edge

```mach
pub rec Edge {
    block:     Block;
    arguments: List[Value];
    entries:   List[u32];
    rank:      u32;
}
```

an edge an instruction holds

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | the target |
| `arguments` | `List[Value]` | one value per parameter of the target, in order |
| `entries` | `List[u32]` | the position of each argument's entry in the use list of the value it names, one per argument |
| `rank` | `u32` | the position of the edge's entry in its target's predecessor list |

### Branch

```mach
pub rec Branch {
    block:     Block;
    arguments: Slice[Value];
}
```

an edge an instruction is asked for

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | the target |
| `arguments` | `Slice[Value]` | one value per parameter of the target, in order |

### Request

```mach
pub rec Request {
    opcode:     Opcode;
    operands:   Slice[Value];
    immediates: Slice[Immediate];
    targets:    Slice[Branch];
}
```

what an instruction is made from, one request record

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | its opcode |
| `operands` | `Slice[Value]` | the fixed operands then the tail, in order |
| `immediates` | `Slice[Immediate]` | one per slot of the opcode's row |
| `targets` | `Slice[Branch]` | one per target, in order |

### Place

```mach
pub tag Place: u8 {
    detached;
    placed: Block;
    erased;
}
```

where an instruction stands in its body

| Case | Payload | |
| :--- | :--- | :--- |
| `detached` |  | listed in no block, for its maker to place |
| `placed` | `Block` | listed in this block |
| `erased` |  | taken out of the body, using nothing and used by nothing |

### InstructionData

```mach
pub rec InstructionData {
    opcode:     Opcode;
    place:      Place;
    operands:   List[Value];
    entries:    List[u32];
    immediates: List[Immediate];
    edges:      List[Edge];
    results:    List[Value];
    metadata:   Metadata;
    points:     Run;
    prev:       Instruction;
    next:       Instruction;
}
```

one instruction

| Field | Type | |
| :--- | :--- | :--- |
| `opcode` | `Opcode` | its opcode |
| `place` | `Place` | where it stands |
| `operands` | `List[Value]` | the fixed operands then the tail, in order |
| `entries` | `List[u32]` | the position of each operand's entry in the use list of the value it names, one per operand |
| `immediates` | `List[Immediate]` | one per slot of the opcode's row |
| `edges` | `List[Edge]` | one per target, in order |
| `results` | `List[Value]` | its results, in order |
| `metadata` | `Metadata` | its metadata record |
| `points` | `Run` | the value binding records standing just before it, empty unless it is placed |
| `prev` | `Instruction` | the instruction before it in its block, `NO_INSTRUCTION` for none. read only while it is placed |
| `next` | `Instruction` | the instruction after it in its block, `NO_INSTRUCTION` for none. read only while it is placed |

## Functions

### own

```mach
pub fun own(a: *std.allocator.Allocator, imm: Immediate) res[Immediate, std.allocator.Error]
```

an immediate the instruction owns, whose lane, place or case list, block, target op or state spelling is its own
copy

| Parameter | |
| :--- | :--- |
| `a` | the allocator the instruction's lists use |
| `imm` | the immediate asked for |
| **returns** | the immediate to keep, or the allocator's refusal |

### alignment

```mach
pub fun alignment(d: *InstructionData) u64
```

the alignment an instruction's row holds as an immediate: the one a load,
a store, a copy or a fill states its addresses may assume, or the one an
alloca places its slot at. every such row holds one, and the check of an
instance refuses one missing or no power of two, so an alignment is never
unstated where one is asked. an instruction whose row holds none, as an
atomic access, gets 1, the alignment every address holds, and what more its
own rules hold is theirs

### returned

```mach
pub fun returned(call: *InstructionData, back: *InstructionData) bool
```

whether `back`, a placed return, gives the results of `call`, a placed call, as the call leaves them: its operands
are the call's results in order, each at the place the call leaves it, which a tail call of the call needs. the
call's places are its second immediate, its arguments' and then its results', and the return's its first

### dnit

```mach
pub fun dnit(a: *std.allocator.Allocator, d: *InstructionData) err[std.allocator.Error]
```

give back what an instruction's immediates own, its lists going with its
body's pools

| Parameter | |
| :--- | :--- |
| `a` | the allocator of the instruction's module |
| `d` | the instruction |
| **returns** | ok, or the allocator's refusal of the first release that failed |

