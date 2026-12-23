[mirl](../../README.md) / [opt](../README.md) / [vectorise](README.md) / **bound**

# mirl.opt.vectorise.bound

the value binding records of a loop whose vector form runs in its place

the vector form works on many trips at once, so a variable the loop binds has no one value while it runs, and the
records that bound it stand in the scalar loop, which may never run. so the code that enters the vector form states
each such variable unavailable, and code that passes the scalar loop by states what its header would have.

Source: [`src/opt/vectorise/bound.mach`](../../../../src/opt/vectorise/bound.mach)

| Functions | |
| :--- | :--- |
| [`hide`](#hide) | state every variable the loop binds unavailable at the builder's point, from which the vector form runs |
| [`leave_header`](#leave_header) | state what the header's records would have where the header is entered with `leave` and leaves at once, at the builder's point: a record that reads a value the loop makes otherwise gives nothing |

---

## Functions

### hide

```mach
pub fun hide(st: *Site, s: *Shape)
```

state every variable the loop binds unavailable at the builder's point, from which the vector form runs

### leave_header

```mach
pub fun leave_header(st: *Site, s: *Shape, leave: Slice[Value])
```

state what the header's records would have where the header is entered with `leave` and leaves at once, at the
builder's point: a record that reads a value the loop makes otherwise gives nothing

