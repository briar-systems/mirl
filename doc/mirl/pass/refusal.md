[mirl](../README.md) / [pass](README.md) / **refusal**

# mirl.pass.refusal

why a pass or an analysis refused a function or a module, the level below a
run's failure, which names the pass and the function

Source: [`src/pass/refusal.mach`](../../../src/pass/refusal.mach)

Uses types from [`mirl.build.failure`](../build/failure.md), [`mirl.ir.cfg.failure`](../ir/cfg/failure.md), [`mirl.ir.debug.table`](../ir/debug/table.md), [`mirl.ir.function`](../ir/function.md), [`mirl.ir.module`](../ir/module.md), [`mirl.target.abi.call`](../target/abi/call.md), [`mirl.target.basis`](../target/basis.md), [`mirl.target.record`](../target/record.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unread`](#unread) | `rec` | the place in a text a pass delivers where the reading stopped, which a refusal keeps since the text does not outlive the pass |
| [`Kept`](#kept) | `tag` | why a slot of a pointer type stays in memory, where a legalisation must take it out |
| [`Exported`](#exported) | `rec` | an exported thread-local global on a target whose build runs one thread |
| [`Resolved`](#resolved) | `rec` | a thread-local global a function that requires constant time reaches through a call of the runtime's resolver, as darwin's thunk or a tls descriptor's resolver, whose code the constant-time check never reads |
| [`Taken`](#taken) | `rec` | a symbol the source defines under a name mirl gives a symbol it delivers, as a helper's, a pooled constant's or the availability byte's, which mirl never takes for its own |
| [`Impure`](#impure) | `rec` | a function stated pure (`mirl.ir.function.pure`) whose body reaches memory outside its frame, as the effects inference finds it (`mirl.pure`) |
| [`Unpromoted`](#unpromoted) | `rec` | a slot a legalisation must take out of memory and cannot |
| [`Unmade`](#unmade) | `rec` | an instruction of the source the build cannot make: the target makes it only under a condition the build does not meet, or under none |
| [`Merge`](#merge) | `tag` | why a pointer or a handle merged where paths join stays, where a legalisation must take it out |
| [`Unmerged`](#unmerged) | `rec` | a pointer or a handle merged where paths join, as a block parameter or a select, that a legalisation must take out and cannot |
| [`Timed`](#timed) | `rec` | a secret a function that requires constant time reaches, which a pass refuses with no condition that would have cleared it, so masc's record is rebuilt from these two where it is spelled |
| [`Copied`](#copied) | `rec` | an instruction of an expanded copy of a constant-time callee whose secrecy or access statement is not its source's, a defect of the copy, since the walk seeds the copy as it seeded the callee only when every one is kept |
| [`Unpassed`](#unpassed) | `rec` | a value of a call, an entry or a return whose signature the target's convention did not classify |
| [`Error`](#error) | `tag` | why a pass or an analysis refused a function or a module |

| Functions | |
| :--- | :--- |
| [`taken`](#taken-1) | the refusal of the symbol `s` of `m`, which has the name mirl delivers what `wanted` names under |
| [`unmade`](#unmade-1) | the refusal of the instruction `i` of `b`, which the build cannot make for `reason` unless it meets `needs` |
| [`unbound`](#unbound) | the refusal of the inline assembly block `i` of `b`, whose operand named `name` binds a value the target holds in no one register |
| [`unlaid`](#unlaid) | the refusal of a failed query of the data layout: the allocator's where storage was refused, else `why` |
| [`lost`](#lost) | a refusal of the allocator, as a pass's failure |
| [`refused`](#refused) | a refusal of the allocator, as the failure of an operation of a pass that answers with a value |
| [`pushed`](#pushed) | push an item onto a vector a pass keeps |
| [`edit`](#edit) | the outcome of an edit of a body, as a pass's failure |

---

## Types

### Unread

```mach
pub rec Unread {
    line:   u32;
    column: u32;
}
```

the place in a text a pass delivers where the reading stopped, which a
refusal keeps since the text does not outlive the pass

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `u32` | the line, from one |
| `column` | `u32` | the byte on that line, from one |

### Kept

```mach
pub tag Kept: u8 {
    escapes;
    held;
    merged;
    unstored;
    secrecy;
}
```

why a slot of a pointer type stays in memory, where a legalisation must take
it out

| Case | Payload | |
| :--- | :--- | :--- |
| `escapes` |  | its address is used other than by loads and stores at its type |
| `held` |  | a kept or volatile access holds it in memory |
| `merged` |  | the values stored to it would merge at the entry, which takes no parameter of its own |
| `unstored` |  | a load no store reaches, which no pointer stands for |
| `secrecy` |  | a load would read a value whose secrecy differs from its own |

### Exported

```mach
pub rec Exported {
    global: Global;
    arch:   str;
    sys:    str;
}
```

an exported thread-local global on a target whose build runs one thread

| Field | Type | |
| :--- | :--- | :--- |
| `global` | `Global` | the global |
| `arch` | `str` | the target's architecture |
| `sys` | `str` | the target's system |

### Resolved

```mach
pub rec Resolved {
    function: Function;
    global:   Global;
}
```

a thread-local global a function that requires constant time reaches through a call of the runtime's resolver, as
darwin's thunk or a tls descriptor's resolver, whose code the constant-time check never reads

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `global` | `Global` | the global |

### Taken

```mach
pub rec Taken {
    symbol:   Symbol;
    wanted:   str;
    location: opt[Location];
}
```

a symbol the source defines under a name mirl gives a symbol it delivers,
as a helper's, a pooled constant's or the availability byte's, which mirl
never takes for its own

| Field | Type | |
| :--- | :--- | :--- |
| `symbol` | `Symbol` | the symbol |
| `wanted` | `str` | what mirl would have delivered under the name, in a few words |
| `location` | `opt[Location]` | where the source defines it, the location of its body's first instruction that states one, none for a global or a declaration |

### Impure

```mach
pub rec Impure {
    function: Function;
    at:       Instruction;
    writes:   bool;
    location: opt[Location];
}
```

a function stated pure (`mirl.ir.function.pure`) whose body reaches memory outside its frame, as the effects
inference finds it (`mirl.pure`)

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function |
| `at` | `Instruction` | the first instruction of its body that reaches there, an access or a call |
| `writes` | `bool` | it writes there, else it reads |
| `location` | `opt[Location]` | the source location that instruction was built for, none for none |

### Unpromoted

```mach
pub rec Unpromoted {
    slot:     Instruction;
    kept:     Kept;
    location: opt[Location];
    variable: opt[Binding];
}
```

a slot a legalisation must take out of memory and cannot

| Field | Type | |
| :--- | :--- | :--- |
| `slot` | `Instruction` | the slot's alloca |
| `kept` | `Kept` | why it stays |
| `location` | `opt[Location]` | the source location the alloca was built for, or else where the variable it holds is declared, none for none |
| `variable` | `opt[Binding]` | the source variable the slot holds, its first debug binding, none for a slot that binds none |

### Unmade

```mach
pub rec Unmade {
    instruction: Instruction;
    opcode:      Opcode;
    location:    opt[Location];
    reason:      str;
    needs:       masc.core.requirement.Requirement;
    operand:     opt[View];
}
```

an instruction of the source the build cannot make: the target makes it only under a condition the build does not
meet, or under none

| Field | Type | |
| :--- | :--- | :--- |
| `instruction` | `Instruction` | the instruction |
| `opcode` | `Opcode` | its opcode |
| `location` | `opt[Location]` | the source location it was built for, none for none |
| `reason` | `str` | what it is and what the build lacks, in a few words |
| `needs` | `masc.core.requirement.Requirement` | the condition the build would have to meet, `requirement.NO_ALTERNATIVES` where the target makes it under none |
| `operand` | `opt[View]` | the name an inline assembly block gives the operand it cannot be made for, none for any other |

### Merge

```mach
pub tag Merge: u8 {
    passed;
    circled;
    held;
    timed;
}
```

why a pointer or a handle merged where paths join stays, where a legalisation must take it out

| Case | Payload | |
| :--- | :--- | :--- |
| `passed` |  | the pointer, or one made from it, is read past its block or passed on an edge |
| `circled` |  | pointers of different bases come round to it through a cycle or through other merges |
| `held` |  | the instructions that read it hold a call, a target op that reads no handle merged there, an assembly block, a slot or another select of pointers, which are never copied onto each path |
| `timed` |  | it is a select no branch may decide, in a function that requires constant time |

### Unmerged

```mach
pub rec Unmerged {
    block:    Block;
    why:      Merge;
    handle:   bool;
    location: opt[Location];
}
```

a pointer or a handle merged where paths join, as a block parameter or a select, that a legalisation must take out
and cannot

| Field | Type | |
| :--- | :--- | :--- |
| `block` | `Block` | the block whose parameter it is, or where the select stands |
| `why` | `Merge` | why it stays |
| `handle` | `bool` | whether it is a handle, a pointer otherwise |
| `location` | `opt[Location]` | the source location of the select or of what reads the parameter, none for none |

### Timed

```mach
pub rec Timed {
    reason:  masc.core.ct.Reason;
    operand: u8;
}
```

a secret a function that requires constant time reaches, which a pass refuses
with no condition that would have cleared it, so masc's record is rebuilt from
these two where it is spelled

| Field | Type | |
| :--- | :--- | :--- |
| `reason` | `masc.core.ct.Reason` | what the secret reached |
| `operand` | `u8` | the operand holding the secret, masc's NO_OPERAND when none names it |

### Copied

```mach
pub rec Copied {
    callee:      Function;
    instruction: Instruction;
}
```

an instruction of an expanded copy of a constant-time callee whose secrecy or access statement is not its source's,
a defect of the copy, since the walk seeds the copy as it seeded the callee only when every one is kept

| Field | Type | |
| :--- | :--- | :--- |
| `callee` | `Function` | the callee whose body was copied |
| `instruction` | `Instruction` | the source instruction, in the callee |

### Unpassed

```mach
pub rec Unpassed {
    why:       mirl.target.abi.call.Error;
    signature: Type;
    function:  Function;
    call:      opt[Instruction];
    location:  opt[Location];
}
```

a value of a call, an entry or a return whose signature the target's convention did not classify

| Field | Type | |
| :--- | :--- | :--- |
| `why` | `mirl.target.abi.call.Error` | why it was not classified, which names the parameter or result where one is at fault (`call.subject`) |
| `signature` | `Type` | the signature |
| `function` | `Function` | the function that makes the call or that is entered and returned from |
| `call` | `opt[Instruction]` | the call, none for the function's own entry and returns |
| `location` | `opt[Location]` | the source location the call was built for, none for none |

### Error

```mach
pub tag Error: u8 {
    alloc:       std.allocator.Error;
    ir:          mirl.ir.module.Error;
    cfg:         mirl.ir.cfg.failure.Error;
    build:       mirl.build.failure.Error;
    reason:      str;
    defect:      str;
    convention:  Unpassed;
    pieces:      Uncarried;
    text:        Unread;
    timing:      Timed;
    condition:   mirl.target.basis.Error;
    unheld:      Type;
    threaded:    Global;
    absent:      Global;
    exported:    Exported;
    resolved:    Resolved;
    specialized: Constant;
    slot:        Unpromoted;
    taken:       Taken;
    unneeded:    u32;
    debug:       mirl.ir.debug.table.Error;
    copied:      Copied;
    merged:      Unmerged;
    stale:       Stale;
    unmade:      Unmade;
    impure:      Impure;
}
```

why a pass or an analysis refused a function or a module

`alloc` is the environment's, `ir`, `cfg`, `build`, `defect`, `pieces`, `text`, `condition`, `unneeded`, `debug` and
`copied` are broken promises of mirl's own, which no source clears, and every other case is the source's or the
target's to clear. a new refusal of the source takes a case of its own or `unmade`, which name where it stands

| Case | Payload | |
| :--- | :--- | :--- |
| `alloc` | `std.allocator.Error` | the allocator refused storage |
| `ir` | `mirl.ir.module.Error` | the module or a body refused an edit or a read |
| `cfg` | `mirl.ir.cfg.failure.Error` | a graph edit or a copy was refused |
| `build` | `mirl.build.failure.Error` | the builder stopped |
| `reason` | `str` | the pass cannot do what the source or the target asks of it here, said in a few words. a pass never falls back to a weaker form without refusing so |
| `defect` | `str` | the pass met what the verifier, the opcode table or an earlier pass rules out, said in a few words |
| `convention` | `Unpassed` | a call, an entry or a return was not classified |
| `pieces` | `Uncarried` | an assignment is not carried in pieces of the ir |
| `text` | `Unread` | a function a pass delivers in the text form was not read, at this place of its text |
| `timing` | `Timed` | a function that requires constant time would take a time that depends on a secret, as masc's refusal of it names |
| `condition` | `mirl.target.basis.Error` | a capability's condition was not read on the build's machine |
| `unheld` | `Type` | a value of this float type, whose format the target holds no unit for and no legalisation computes yet |
| `threaded` | `Global` | this thread-local global, on a target whose build runs threads and whose threads reach no thread-local variable yet |
| `absent` | `Global` | this thread-local global, on a system that keeps no thread-local storage, as uefi |
| `exported` | `Exported` | this exported thread-local global, on a target whose build runs one thread, which no image exports as a thread-local variable |
| `resolved` | `Resolved` | a thread-local global a constant-time function reaches through a call of the runtime's resolver, which the check cannot see into |
| `specialized` | `Constant` | this specialization constant, on a target that holds none |
| `slot` | `Unpromoted` | a slot the target holds no pointer in, which promotion cannot take out of memory |
| `taken` | `Taken` | a symbol the source defines under a name mirl delivers a symbol of its own under |
| `unneeded` | `u32` | a read of the analysis registry row its pass's record does not name in `needs`, a defect of the record |
| `debug` | `mirl.ir.debug.table.Error` | the module's debug table refused an entry |
| `copied` | `Copied` | an instruction of an expanded copy of a constant-time callee that lost a secrecy bit or an access statement of its source |
| `merged` | `Unmerged` | a pointer merged where paths join that the target holds no representation for, which a legalisation cannot take out |
| `stale` | `Stale` | a function that requires constant time whose own frame reads a slot no store of it reaches first, which its walk would take as public (`mirl.ct.fresh`) |
| `unmade` | `Unmade` | an instruction of the source the build cannot make, which the source or the build's selection clears |
| `impure` | `Impure` | a function stated pure whose body reaches memory outside its frame |

## Functions

### taken

```mach
pub fun taken(m: *mirl.ir.module.Module, s: Symbol, wanted: str) Error
```

the refusal of the symbol `s` of `m`, which has the name mirl delivers what
`wanted` names under

### unmade

```mach
pub fun unmade(b: *mirl.ir.function.Body, i: Instruction, reason: str, needs: masc.core.requirement.Requirement) Error
```

the refusal of the instruction `i` of `b`, which the build cannot make for `reason` unless it meets `needs`

### unbound

```mach
pub fun unbound(b: *mirl.ir.function.Body, i: Instruction, name: View) Error
```

the refusal of the inline assembly block `i` of `b`, whose operand named `name` binds a value the target holds in no
one register

### unlaid

```mach
pub fun unlaid(e: mirl.target.record.Error, why: str) Error
```

the refusal of a failed query of the data layout: the allocator's where storage was refused, else `why`

| Parameter | |
| :--- | :--- |
| `e` | why the layout did not answer |
| `why` | what was being laid out, in a reader's words |
| **returns** | the refusal |

### lost

```mach
pub fun lost(e: std.allocator.Error) err[Error]
```

a refusal of the allocator, as a pass's failure

### refused

```mach
pub fun refused[T](e: std.allocator.Error) res[T, Error]
```

a refusal of the allocator, as the failure of an operation of a pass that answers with a value

| Parameter | |
| :--- | :--- |
| `[T]` | what the operation answers otherwise |
| `e` | the refusal |
| **returns** | it, as a pass's failure |

### pushed

```mach
pub fun pushed[T](v: *std.collections.vector.Vector[T], item: T) err[Error]
```

push an item onto a vector a pass keeps

| Parameter | |
| :--- | :--- |
| `[T]` | the item's type |
| `v` | the vector |
| `item` | the item |
| **returns** | ok, or the allocator's refusal as a pass's failure |

### edit

```mach
pub fun edit(r: err[mirl.ir.module.Error]) err[Error]
```

the outcome of an edit of a body, as a pass's failure

