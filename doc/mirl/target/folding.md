[mirl](../README.md) / [target](README.md) / **folding**

# mirl.target.folding

what a target's selection takes into a memory operand: the steps forming an address, into that of the load or store
that reads it, and the load of a vector, into that of the operation that reads it

the inliner sizes a body as the target emits it (`mirl.opt.inline`), and an address step a load or store names in
its own operand is no instruction of its own. each family answers from its own description of the addresses its
instructions name: the register family from the address forms of its selection table and the memory positions of
masc's rows (`mirl.machine.select.form.folds`), wasm from the memarg's offset, and spir-v from nothing, its typed
steps reaching memory through access chains of their own

the vectoriser asks the second of a vector a loop reads and has no register for, which lies in memory and is read from
there by an instruction of its own only where the operation does not

Source: [`src/target/folding.mach`](../../../src/target/folding.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Reach`](#reach) | `rec` | the address a load or a store reads, past the value its steps start from: a constant displacement and an index scaled by a power of two, as `mirl.legal.address` folds the steps into one `ptr.add` of each |
| [`Folds`](#folds) | `def` | whether code under a basis names an address of a reach in the memory operand of its access |
| [`Takes`](#takes) | `def` | whether code under a basis reads an operand of an operation over packed lanes from memory in the instruction that computes it |

---

## Types

### Reach

```mach
pub rec Reach {
    disp:  i64;
    index: bool;
    scale: u8;
    store: bool;
    bits:  u32;
}
```

the address a load or a store reads, past the value its steps start from: a constant displacement and an index
scaled by a power of two, as `mirl.legal.address` folds the steps into one `ptr.add` of each

| Field | Type | |
| :--- | :--- | :--- |
| `disp` | `i64` | the bytes every constant step adds, read as signed at the address's width |
| `index` | `bool` | whether a step adds an index not constant |
| `scale` | `u8` | the power of two the index is scaled by, 0 for a byte index or none |
| `store` | `bool` | whether the access is a store |
| `bits` | `u32` | the width of the address in bits |

### Folds

```mach
pub def Folds: fun(*Basis, Reach) bool
```

whether code under a basis names an address of a reach in the memory operand of its access

### Takes

```mach
pub def Takes: fun(*Basis, Opcode) bool
```

whether code under a basis reads an operand of an operation over packed lanes from memory in the instruction that computes
it

