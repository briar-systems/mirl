[mirl](../README.md) / [transform](README.md) / **readers**

# mirl.transform.readers

the functions of a module that read a constant

a run over the whole module that changes a constant, a global or what an address reaches changes the meaning of every
function that reads it, and marks each (`mirl.pass.record.Changed`). a test says which constants are meant, so each
run states only its own.

Source: [`src/transform/readers.mach`](../../../src/transform/readers.mach)

| Functions | |
| :--- | :--- |
| [`reads`](#reads) | whether function `f` holds a constant a test holds of |
| [`mark`](#mark) | mark every function that holds a constant a test holds of (`reads`) |
| [`addresses`](#addresses) | the test of an address of global `g`, at whatever offset |

---

## Functions

### reads

```mach
pub fun reads[W](m: *Module, f: Function, w: *W, test: fun(*W, *ConstantData) bool) bool
```

whether function `f` holds a constant a test holds of

| Parameter | |
| :--- | :--- |
| `[W]` | what the test reads beside the constant |
| `m` | the module |
| `f` | the function |
| `w` | the test's own |
| `test` | whether a constant is meant |
| **returns** | whether some value of the body is such a constant |

### mark

```mach
pub fun mark[W](m: *Module, w: *W, test: fun(*W, *ConstantData) bool, marks: *Changed)
```

mark every function that holds a constant a test holds of (`reads`)

| Parameter | |
| :--- | :--- |
| `[W]` | what the test reads beside the constant |
| `m` | the module |
| `w` | the test's own |
| `test` | whether a constant is meant |
| `marks` | the marks of the run that changed what such a constant means |

### addresses

```mach
pub fun addresses(g: *Global, k: *ConstantData) bool
```

the test of an address of global `g`, at whatever offset

