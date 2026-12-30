[mirl](../README.md) / [ct](README.md) / **global**

# mirl.ct.global

the secret globals of a module, as the constant-time walk and the verifier read them

a global states its secrecy (`mirl.ir.global.Secrecy`): the whole global or
the byte ranges of an aggregate's secret fields and elements. every walk of
a constant-time function's code seeds each secret range of every global of
its module as the bytes of a global off its symbol's address
(`walk.Seed.symbol`), secret for the whole function. the walk names a symbol
by a handle its caller gives, one per function and global of the module
here (`handle`), the handle each site of the code names too, so the walk
places an access of a global wherever its address is formed. an address the
ir forms from a global's, through constant offsets, members and indexes, is
placed here (`reached`), which the verifier holds a load of secret bytes to
a secret result by and a callee's reads are known to be of secret globals by.

Source: [`src/ct/global.mach`](../../../src/ct/global.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Reach`](#reach) | `rec` | a global an address is formed from and where in it |

| Functions | |
| :--- | :--- |
| [`handle`](#handle) | the walk's handle of a function or global of the module, never 0, which masc keeps for no symbol |
| [`seeds`](#seeds) | the walk's seed of each secret range of every global of `m`, each the bytes of a global off its symbol, into `out` |
| [`extents`](#extents) | the walk's extent of each secret range of every global of `m`, off its symbol, into `out` |
| [`any`](#any) | whether `m` holds a global that states a secret byte |
| [`constant_of`](#constant_of) | the signed value of an integer constant in a body |
| [`reached`](#reached) | the global address `v` of body `b` of module `m` is formed from, laid out by `l`: an address constant of a global past its steps (`mirl.target.steps`), its offset known where every step's is |
| [`reads_secret`](#reads_secret) | whether a read of a value of type `ty` at address `v` of body `b` may take a byte of a secret range of the global it is formed from, the value and the global laid out by `l` in the address's space: false for an address of no global the ir places, and any byte of a secret global where either size is not known |

---

## Types

### Reach

```mach
pub rec Reach {
    global: Global;
    space:  u32;
    offset: opt[i64];
}
```

a global an address is formed from and where in it

| Field | Type | |
| :--- | :--- | :--- |
| `global` | `Global` | the global |
| `space` | `u32` | the address space of the address, which the global is laid out in as it reads it |
| `offset` | `opt[i64]` | the byte offset from its start, none when it is not known |

## Functions

### handle

```mach
pub fun handle(s: Symbol) u32
```

the walk's handle of a function or global of the module, never 0, which masc keeps for no symbol

### seeds

```mach
pub fun seeds(m: *Module, l: *Layout, out: *std.collections.vector.Vector[masc.walk.Seed]) err[std.allocator.Error]
```

the walk's seed of each secret range of every global of `m`, each the bytes of a global off its symbol, into `out`.
the walk reads the placed image, whose globals the hand-over lays out in the default space

### extents

```mach
pub fun extents(m: *Module, l: *Layout, out: *std.collections.vector.Vector[masc.walk.Extent]) err[std.allocator.Error]
```

the walk's extent of each secret range of every global of `m`, off its symbol, into `out`

### any

```mach
pub fun any(m: *Module) bool
```

whether `m` holds a global that states a secret byte

### constant_of

```mach
pub fun constant_of(m: *Module, b: *Body, v: Value) opt[i64]
```

the signed value of an integer constant in a body

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `b` | the body |
| `v` | the value |
| **returns** | its value, none unless it is an integer constant of at most 64 bits |

### reached

```mach
pub fun reached(m: *Module, l: *Layout, b: *Body, v: Value) opt[Reach]
```

the global address `v` of body `b` of module `m` is formed from, laid out by `l`: an address constant of a global
past its steps (`mirl.target.steps`), its offset known where every step's is. none for an address of no global, or
one formed any other way, as one a block parameter, a load or a call gives

### reads_secret

```mach
pub fun reads_secret(m: *Module, l: *Layout, b: *Body, v: Value, ty: Type) bool
```

whether a read of a value of type `ty` at address `v` of body `b` may take a byte of a secret range of the global it
is formed from, the value and the global laid out by `l` in the address's space: false for an address of no global
the ir places, and any byte of a secret global where either size is not known

