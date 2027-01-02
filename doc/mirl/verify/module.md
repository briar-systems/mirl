[mirl](../README.md) / [verify](README.md) / **module**

# mirl.verify.module

the rules over a module's own tables: its target, types, constants, globals,
attributes, linkage and placement

Source: [`src/verify/module.mach`](../../../src/verify/module.mach)

Uses types from [`mirl.ir.global`](../ir/global.md), [`mirl.ir.module`](../ir/module.md).

| Type | | |
| :--- | :--- | :--- |
| [`Unfit`](#unfit) | `tag` | why an attribute does not fit the schema of the target the module names |
| [`Misplaced`](#misplaced) | `tag` | why a section a global states does not hold it |

| Functions | |
| :--- | :--- |
| [`target_named`](#target_named) | the target is the one the module names, and declares every fact |
| [`widths`](#widths) | every integer type of the type table has a legal width |
| [`conventions`](#conventions) | every function type names a convention row its target states: none for the default, or the name of one of its rows |
| [`offsets`](#offsets) | every pointer type names an address space the target's data layout states, every defined global's type has an extent in the default space, as the hand-over asks for it, and every type that states its own layout, by offsets, a stride, an alignment or packing, lays out by the rules of some address space of the target |
| [`specializations`](#specializations) | every specialization constant agrees with every other of its id in its type and default, and stands on a target that states it to its consumer, or that folds it to its default before legalisation ends |
| [`initials`](#initials) | every global's initial value is a constant of its type |
| [`unfit`](#unfit-1) | why the first of a symbol's attributes that does not fit the schema of the target the module names does not, none when every one fits |
| [`attributes`](#attributes) | every attribute is one the schema of the target's family defines, of its kind of datum and attachment, and keeps its entry's rule |
| [`extensions`](#extensions) | every extension a function admits past the build's has a name, and no name stands twice in one function's list |
| [`names_erased`](#names_erased) | whether a constant holds the address of an erased function at any depth |
| [`linkages`](#linkages) | every function and global another module defines has a binding other objects may refer to, so the definition can be found, and every exported one is defined here with a binding and visibility other images may refer to, as a shared image exports only a definition it can show |
| [`promises`](#promises) | every promise a function's declaration makes of its result (`FunctionData.promises`) names a pointer its signature's one result holds, and no two are of one pointer or of pointers in one union's bytes |
| [`vectorised`](#vectorised) | no function states both that no loop of it is vectorised (`Vectorising.never`) and that the outer trips of its nests may run in lanes (`FunctionData.uneven`) |
| [`availables`](#availables) | every function whose body is a copy of another module's definition (`FunctionData.available`) has the body, and a linkage a declaration of that definition may have: a binding other objects may refer to, and none of the marks the definition alone states |
| [`misplaced`](#misplaced-1) | why a global's stated section does not hold it, none when it does or it states none |
| [`placements`](#placements) | every section a global states holds it: thread-local exactly when the global is, writable unless the global is constant, and zero filled only for a global that is not constant and whose initial value is every bit zero |
| [`threads`](#threads) | no initial value holds the address of a thread-local global, which has no one static address, whether the global is stated in the module or declared |
| [`handles`](#handles) | every handle type is of a kind its target mints, with the operands its kind's row takes: at least its least and at most its operands, each a word it lists or a type it admits |
| [`absolutes`](#absolutes) | every fixed address a global's initial value holds stands on a target that addresses memory physically and fits its pointer |

---

## Types

### Unfit

```mach
pub tag Unfit: u8 {
    family;
    name;
    attaches;
    datum;
    check: *Violation;
}
```

why an attribute does not fit the schema of the target the module names

| Case | Payload | |
| :--- | :--- | :--- |
| `family` |  | it is of a family other than the schema's, or the target accepts none |
| `name` |  | the schema defines no attribute of its name |
| `attaches` |  | its entry attaches to the other kind of symbol |
| `datum` |  | its datum is not of its entry's kind |
| `check` | `*Violation` | it breaks its entry's rule, by the violation the rule names |

### Misplaced

```mach
pub tag Misplaced: u8 {
    thread;
    written;
    constant;
    filled;
}
```

why a section a global states does not hold it

| Case | Payload | |
| :--- | :--- | :--- |
| `thread` |  | it is thread-local exactly when the global is not |
| `written` |  | the program cannot write it, and the global is not constant |
| `constant` |  | it is zero filled, and the global is constant |
| `filled` |  | it is zero filled, and the global's initial value is not every bit zero |

## Functions

### target_named

```mach
pub fun target_named(run: *Run) err[Error]
```

the target is the one the module names, and declares every fact

### widths

```mach
pub fun widths(run: *Run) err[Error]
```

every integer type of the type table has a legal width

### conventions

```mach
pub fun conventions(run: *Run) err[Error]
```

every function type names a convention row its target states: none for
the default, or the name of one of its rows. a target with no rows states
none to name

### offsets

```mach
pub fun offsets(run: *Run) err[Error]
```

every pointer type names an address space the target's data layout states,
every defined global's type has an extent in the default space, as the
hand-over asks for it, and every type that states its own layout, by
offsets, a stride, an alignment or packing, lays out by the rules of some
address space of the target. a type names no space, so no one space is the
one it is held to

### specializations

```mach
pub fun specializations(run: *Run) err[Error]
```

every specialization constant agrees with every other of its id in its type
and default, and stands on a target that states it to its consumer, or that
folds it to its default before legalisation ends

### initials

```mach
pub fun initials(run: *Run) err[Error]
```

every global's initial value is a constant of its type

### unfit

```mach
pub fun unfit(m: *mirl.ir.module.Module, caps: *Capabilities, attaches: Attaches, list: Slice[Attribute]) opt[Unfit]
```

why the first of a symbol's attributes that does not fit the schema of the
target the module names does not, none when every one fits

| Parameter | |
| :--- | :--- |
| `m` | the module, whose constants are well formed |
| `caps` | the target's declarations |
| `attaches` | the kind of symbol the attributes are attached to |
| `list` | every attribute attached to the symbol |

### attributes

```mach
pub fun attributes(run: *Run) err[Error]
```

every attribute is one the schema of the target's family defines, of its
kind of datum and attachment, and keeps its entry's rule

### extensions

```mach
pub fun extensions(run: *Run) err[Error]
```

every extension a function admits past the build's has a name, and no name
stands twice in one function's list

### names_erased

```mach
pub fun names_erased(m: *mirl.ir.module.Module, c: Constant) bool
```

whether a constant holds the address of an erased function at any depth

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `c` | the constant |
| **returns** | true if it does |

### linkages

```mach
pub fun linkages(run: *Run) err[Error]
```

every function and global another module defines has a binding other objects
may refer to, so the definition can be found, and every exported one is
defined here with a binding and visibility other images may refer to, as a
shared image exports only a definition it can show

### promises

```mach
pub fun promises(run: *Run) err[Error]
```

every promise a function's declaration makes of its result (`FunctionData.promises`) names a pointer its signature's
one result holds, and no two are of one pointer or of pointers in one union's bytes

### vectorised

```mach
pub fun vectorised(run: *Run) err[Error]
```

no function states both that no loop of it is vectorised (`Vectorising.never`) and that the outer trips of its nests may
run in lanes (`FunctionData.uneven`)

### availables

```mach
pub fun availables(run: *Run) err[Error]
```

every function whose body is a copy of another module's definition (`FunctionData.available`) has the body, and a
linkage a declaration of that definition may have: a binding other objects may refer to, and none of the marks the
definition alone states

### misplaced

```mach
pub fun misplaced(m: *mirl.ir.module.Module, g: *mirl.ir.global.Node) opt[Misplaced]
```

why a global's stated section does not hold it, none when it does or it states none

| Parameter | |
| :--- | :--- |
| `m` | the module |
| `g` | the global |
| **returns** | why, none for nothing wrong |

### placements

```mach
pub fun placements(run: *Run) err[Error]
```

every section a global states holds it: thread-local exactly when the global
is, writable unless the global is constant, and zero filled only for a
global that is not constant and whose initial value is every bit zero. a
function states a section or an alignment only on a target that honours it,
a mirl-defined rule no format spec states, and every section a function
states is of a kind that executes

### threads

```mach
pub fun threads(run: *Run) err[Error]
```

no initial value holds the address of a thread-local global, which has no one
static address, whether the global is stated in the module or declared

### handles

```mach
pub fun handles(run: *Run) err[Error]
```

every handle type is of a kind its target mints, with the operands its
kind's row takes: at least its least and at most its operands, each a word
it lists or a type it admits

### absolutes

```mach
pub fun absolutes(run: *Run) err[Error]
```

every fixed address a global's initial value holds stands on a target that addresses memory physically and fits its
pointer. code never holds one, since a body refuses it as an operand (`mirl.ir.body.constant`)

