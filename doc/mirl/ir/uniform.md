[mirl](../README.md) / [ir](README.md) / **uniform**

# mirl.ir.uniform

whether a vector holds one value in every lane, read off how it is made

a target's selection asks it of a shift's count, to choose the shorter form
that shifts every lane by one count, as sse2's psll by a register: a build
of one value, a splat, or of constants of one bits, a constant whose lanes
are one bits, a plain public load of that type at offset zero of a fixed
public global with such an initial value, as the pool makes one, or a block
parameter every edge passes such a value or the parameter itself, as the
vectoriser carries a splat it takes once outside the loop. nothing else is
taken for one, whatever its lanes hold when it runs. where that one value is
a known integer, `bits` gives it, for a shift by an immediate, as aarch64's
shl by one. what either answers picks instructions alone: whether a shift the
source writes packed stays so is the vector legalisation's, by the operation
and its lane types.

Source: [`src/ir/uniform.mach`](../../../src/ir/uniform.mach)

| Functions | |
| :--- | :--- |
| [`uniform`](#uniform) | whether a vector value of a body holds one value in every lane |
| [`bits`](#bits) | the integer every lane of a vector value of a body holds, where how it is made gives one known constant: a splat or a build of constants of one bits, a constant whose lanes are one bits, a load of a pooled one, or a block parameter every edge passes one such integer, the shapes `uniform` takes with the value known |

---

## Functions

### uniform

```mach
pub fun uniform(m: *Module, b: *Body, x: Value) bool
```

whether a vector value of a body holds one value in every lane

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body the value is of |
| `x` | the value |
| **returns** | whether how it is made gives one value in every lane |

### bits

```mach
pub fun bits(m: *Module, b: *Body, x: Value) opt[u64]
```

the integer every lane of a vector value of a body holds, where how it is
made gives one known constant: a splat or a build of constants of one bits,
a constant whose lanes are one bits, a load of a pooled one, or a block
parameter every edge passes one such integer, the shapes `uniform` takes
with the value known

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body the value is of |
| `x` | the value |
| **returns** | the bits of the integer every lane holds, none where how it is made gives no one integer of at most 64 bits |

