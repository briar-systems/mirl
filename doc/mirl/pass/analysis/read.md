[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **read**

# mirl.pass.analysis.read

what the analyses read of a function's values: a constant's number and the
instruction that defines a value

Source: [`src/pass/analysis/read.mach`](../../../../src/pass/analysis/read.mach)

Uses types from [`mirl.ir.module`](../../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Konst`](#konst) | `rec` | a value read as a number |

| Functions | |
| :--- | :--- |
| [`konst`](#konst-1) | the number a value holds when it is an integer constant or a zero constant |
| [`made`](#made) | the instruction whose result a value is, none for a parameter or constant |
| [`subject`](#subject) | the type a subject of a row names in an instruction: an operand's, or the one a type immediate holds |
| [`function_of`](#function_of) | the function whose address an instruction's row forms, none for any other |
| [`calls`](#calls) | whether an instruction is a call, before or after the abi placed its pieces |
| [`declared`](#declared) | the declaration a call trusts its callee to keep: that of the function it names (`callee`), else the one it states for a callee it reaches through a value (`Metadata.stated`), none for a call that states none |
| [`call_effects`](#call_effects) | what a call may do beyond its callee's frame, as the declaration it trusts states (`function.call_effects`), anything for a call that trusts none |
| [`callee`](#callee) | the function a call calls, by its callee operand: the address of a function as a constant of no offset or as the result of an instruction whose row forms it, none for a callee of any other kind |

---

## Types

### Konst

```mach
pub rec Konst {
    ok:    bool;
    value: Wide;
}
```

a value read as a number

| Field | Type | |
| :--- | :--- | :--- |
| `ok` | `bool` | the value is an integer constant or a zero constant |
| `value` | `Wide` | its bits, zero extended |

## Functions

### konst

```mach
pub fun konst(m: *Module, b: *Body, v: Value) res[Konst, mirl.ir.module.Error]
```

the number a value holds when it is an integer constant or a zero constant

### made

```mach
pub fun made(b: *Body, v: Value) opt[*InstructionData]
```

the instruction whose result a value is, none for a parameter or constant

### subject

```mach
pub fun subject(b: *Body, d: *InstructionData, at: Subject) opt[Type]
```

the type a subject of a row names in an instruction: an operand's, or the one a type immediate holds

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `d` | the instruction |
| `at` | where the row says the type stands |
| **returns** | the type, none where the instruction holds none there |

### function_of

```mach
pub fun function_of(ins: *InstructionData) opt[Function]
```

the function whose address an instruction's row forms, none for any other

### calls

```mach
pub fun calls(ins: *InstructionData) bool
```

whether an instruction is a call, before or after the abi placed its pieces

### declared

```mach
pub fun declared(m: *Module, b: *Body, ins: *InstructionData) opt[*FunctionData]
```

the declaration a call trusts its callee to keep: that of the function it names (`callee`), else the one it states for
a callee it reaches through a value (`Metadata.stated`), none for a call that states none

### call_effects

```mach
pub fun call_effects(m: *Module, b: *Body, ins: *InstructionData) Effects
```

what a call may do beyond its callee's frame, as the declaration it trusts states (`function.call_effects`), anything
for a call that trusts none

### callee

```mach
pub fun callee(m: *Module, b: *Body, ins: *InstructionData) opt[Function]
```

the function a call calls, by its callee operand: the address of a function as a constant of no offset or as the
result of an instruction whose row forms it, none for a callee of any other kind

