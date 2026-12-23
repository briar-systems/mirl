[mirl](../../README.md) / [pass](../README.md) / [analysis](README.md) / **entered**

# mirl.pass.analysis.entered

the functions of a module an indirect branch may enter, whose entries begin with the target's entry landing under
branch target identification (`mirl.machine.select.landing`)

a function is entered indirectly unless every way to it is a direct call of this module. one seen past its object
(`linkage.external`) or exported may be called through a pointer another object made, and one its loader runs at
start is called through the initialisers' table. one whose address is a value anywhere but the callee of a call,
where a direct call names it (`read.callee`), is called through whatever holds that value: an address read in a
body, as an operand of anything else or an edge's argument, at an offset, or in a global's initial value at any
depth. a function no such way reaches is entered only by the direct calls and jumps of its own object.

the last of those ways is also which functions' addresses the module takes (`taken`): one whose address is a value
is significant, as code may compare it, and one only called directly is not, which an object states for a link that
folds identical code.

cost: linear in the module's values, their uses and its constants.

Source: [`src/pass/analysis/entered.mach`](../../../../src/pass/analysis/entered.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Entered`](#entered) | `rec` | by function of the module, whether an indirect branch may enter it |

| Functions | |
| :--- | :--- |
| [`dnit`](#dnit) | give back the storage of the marks |
| [`none`](#none) | no function marked |
| [`entered`](#entered-1) | whether an indirect branch may enter function `f` |
| [`taken`](#taken) | whether the module takes the address of function `f` as a value, other than as the callee of a direct call |
| [`of`](#of) | the functions of module `m` an indirect branch may enter |

---

## Types

### Entered

```mach
pub rec Entered {
    entered: std.collections.vector.Vector[bool];
    taken:   std.collections.vector.Vector[bool];
    seen:    std.collections.vector.Vector[bool];
}
```

by function of the module, whether an indirect branch may enter it

| Field | Type | |
| :--- | :--- | :--- |
| `entered` | `std.collections.vector.Vector[bool]` | by function, whether it is entered indirectly |
| `taken` | `std.collections.vector.Vector[bool]` | by function, whether the module takes its address as a value |
| `seen` | `std.collections.vector.Vector[bool]` | by constant, whether its tree was walked for addresses |

## Functions

### dnit

```mach
pub fun dnit(e: *Entered)
```

give back the storage of the marks

### none

```mach
pub fun none(a: *std.allocator.Allocator) Entered
```

no function marked

### entered

```mach
pub fun entered(e: *Entered, f: Function) bool
```

whether an indirect branch may enter function `f`

### taken

```mach
pub fun taken(e: *Entered, f: Function) bool
```

whether the module takes the address of function `f` as a value, other than as the callee of a direct call

### of

```mach
pub fun of(a: *std.allocator.Allocator, m: *Module) res[Entered, std.allocator.Error]
```

the functions of module `m` an indirect branch may enter

