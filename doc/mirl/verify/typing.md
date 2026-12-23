[mirl](../README.md) / [verify](README.md) / **typing**

# mirl.verify.typing

the rules the opcode rows state: each instruction's typing and its results' secrecy

the verifier holds no typing rule of its own. it reads each walked
instruction to the one checker and holds the stored results to the answer.

Source: [`src/verify/typing.mach`](../../../src/verify/typing.mach)

| Functions | |
| :--- | :--- |
| [`typing`](#typing) | every walked instruction is an instance its opcode's row types, giving the results it holds, each read once for this rule and the secrecy rule |
| [`secrecy`](#secrecy) | every result is secret exactly when its row's secrecy rule says, and no edge passes a secret value to a public parameter, as the typing rule's walk found |

---

## Functions

### typing

```mach
pub fun typing(run: *Run) err[Error]
```

every walked instruction is an instance its opcode's row types, giving the
results it holds, each read once for this rule and the secrecy rule

### secrecy

```mach
pub fun secrecy(run: *Run) err[Error]
```

every result is secret exactly when its row's secrecy rule says, and no edge
passes a secret value to a public parameter, as the typing rule's walk found

