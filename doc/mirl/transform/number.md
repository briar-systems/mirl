[mirl](../README.md) / [transform](README.md) / **number**

# mirl.transform.number

convert between IR constants and fold values

Source: [`src/transform/number.mach`](../../../src/transform/number.mach)

Uses types from [`mirl.fold.record`](../fold/record.md), [`mirl.pass.refusal`](../pass/refusal.md).

| Functions | |
| :--- | :--- |
| [`read`](#read) | a constant value as the folder reads it, none when it is not a number or a vector of numbers, or when its consumer sets it |
| [`same_value`](#same_value) | whether two folder values are the same type with the same bits in every lane |
| [`place`](#place) | the value of a folded constant in the function |
| [`held`](#held) | whether a constant of a type is one the build holds: any but a float, or a vector of floats, of a format the build holds no row of |
| [`rules`](#rules) | the nan the build's float operations return in each format, at the format's index, as the folder reads it, owned by the caller until `rules_free` |
| [`rules_free`](#rules_free) | give back the rules `rules` made |
| [`unfolded`](#unfolded) | the refusal a folder error stands for |
| [`zero_of`](#zero_of) | the zero of a type, an integer, a float or a vector of either |

---

## Functions

### read

```mach
pub fun read(m: *Module, b: *Body, scratch: *std.allocator.Allocator, v: Value) res[opt[mirl.fold.record.Value], mirl.pass.refusal.Error]
```

a constant value as the folder reads it, none when it is not a number or a
vector of numbers, or when its consumer sets it

### same_value

```mach
pub fun same_value(x: mirl.fold.record.Value, y: mirl.fold.record.Value) bool
```

whether two folder values are the same type with the same bits in every lane

| Parameter | |
| :--- | :--- |
| `x` | one value |
| `y` | the other |
| **returns** | true when type, lane count and every word of every lane agree |

### place

```mach
pub fun place(m: *Module, f: Function, scratch: *std.allocator.Allocator, v: mirl.fold.record.Value) res[Value, mirl.pass.refusal.Error]
```

the value of a folded constant in the function

### held

```mach
pub fun held(c: *Context, ty: Type) res[bool, mirl.pass.refusal.Error]
```

whether a constant of a type is one the build holds: any but a float, or a vector of floats, of a format the build
holds no row of

| Parameter | |
| :--- | :--- |
| `c` | the run |
| `ty` | the constant's type |
| **returns** | whether it is held, or why a condition could not be read |

### rules

```mach
pub fun rules(c: *Context, a: *std.allocator.Allocator) res[Slice[Nans], mirl.pass.refusal.Error]
```

the nan the build's float operations return in each format, at the format's
index, as the folder reads it, owned by the caller until `rules_free`

### rules_free

```mach
pub fun rules_free(a: *std.allocator.Allocator, r: Slice[Nans])
```

give back the rules `rules` made

### unfolded

```mach
pub fun unfolded(r: mirl.fold.record.Error) mirl.pass.refusal.Error
```

the refusal a folder error stands for

| Parameter | |
| :--- | :--- |
| `r` | the folder's error |
| **returns** | an allocation failure as itself, any other error as a reason naming it |

### zero_of

```mach
pub fun zero_of(m: *Module, scratch: *std.allocator.Allocator, ty: Type) res[mirl.fold.record.Value, mirl.pass.refusal.Error]
```

the zero of a type, an integer, a float or a vector of either

