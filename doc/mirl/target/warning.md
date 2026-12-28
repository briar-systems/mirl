[mirl](../README.md) / [target](README.md) / **warning**

# mirl.target.warning

the warnings a compilation gives, which it returns as data and never writes,
so a front end decides how to show them, or to refuse one its build does not
accept. a back end or a pass of the
schedule appends each to the list the compilation hands it, and a new kind
of warning is a new case of `Warning`, with no change to how one is handed
back

Source: [`src/target/warning.mach`](../../../src/target/warning.mach)

Uses types from [`mirl.ct`](../ct.md).

| Type | | |
| :--- | :--- | :--- |
| [`Cause`](#cause) | `tag` | why a vector operation of the source runs as scalar code |
| [`Scalarized`](#scalarized) | `rec` | a lanewise operation or a reduction of the source that the vector legalisation takes lane by lane, in whole or in part (`mirl.legal.vector`), given in every build |
| [`Barred`](#barred) | `tag` | why a call of a function that states its calls are expanded in place stays a call |
| [`Unexpanded`](#unexpanded) | `rec` | a call the inliner left (`mirl.opt.inline`) of a function whose declaration states its calls are expanded in place (`mirl.ir.function.Inlining.always`), given in a build that runs the inliner |
| [`Warning`](#warning) | `tag` | one warning a compilation gave |

---

## Types

### Cause

```mach
pub tag Cause: u8 {
    computed;
    unheld;
    unitless;
    timed;
}
```

why a vector operation of the source runs as scalar code

| Case | Payload | |
| :--- | :--- | :--- |
| `computed` |  | a vector unit of the target holds its lanes and none the build meets computes it |
| `unheld` |  | no vector unit the build meets holds some of its lanes |
| `unitless` |  | the build meets no vector unit of the target |
| `timed` |  | its function requires constant time, and the build's code for its lanes or its operation on a unit is not timed relative to the lanes taken one by one under the modes the function is read under (`mirl.machine.select.served`) |

### Scalarized

```mach
pub rec Scalarized {
    function: Function;
    location: opt[Location];
    opcode:   Opcode;
    vector:   Type;
    cause:    Cause;
}
```

a lanewise operation or a reduction of the source that the vector
legalisation takes lane by lane, in whole or in part (`mirl.legal.vector`),
given in every build. one is given per operation, type and source position
where the operation carries a location, and per operation, type and function
where it does not.
a front end shows the computed ones as warnings where it has the location,
and one whose build requires packed vector forms refuses every one

| Field | Type | |
| :--- | :--- | :--- |
| `function` | `Function` | the function holding it |
| `location` | `opt[Location]` | its source location, none in a module lowered without debug information |
| `opcode` | `Opcode` | the operation |
| `vector` | `Type` | the vector type it is stated at, its first vector operand's, or a select's first selected vector's |
| `cause` | `Cause` | why it runs as scalar code |

### Barred

```mach
pub tag Barred: u8 {
    recursion;
    extension: View;
    statement;
    timed;
    marked;
    body;
    passed;
}
```

why a call of a function that states its calls are expanded in place stays a call

| Case | Payload | |
| :--- | :--- | :--- |
| `recursion` |  | the caller and the callee are in one recursion, which is never expanded |
| `extension` | `View` | the callee names this extension past the build's and the caller does not, so the caller may not run its code. a view of the callee's declaration |
| `statement` |  | the callee states how its loops or branches are made, or the caller states its loops are never vectorised, which holds for that function alone |
| `timed` |  | the caller is held to constant time and the two declarations do not make the call a trusted one |
| `marked` |  | the call is kept or volatile |
| `body` |  | the callee's body cannot be copied: it makes a stack slot outside its entry or of a size found at run time, or the entry of one of the two is already placed |
| `passed` |  | the call's arguments and results are not the callee's in number, type and secrecy, or it passes a pointer the target charges a call for |

### Unexpanded

```mach
pub rec Unexpanded {
    caller:   Function;
    callee:   Function;
    location: opt[Location];
    why:      Barred;
}
```

a call the inliner left (`mirl.opt.inline`) of a function whose declaration states its calls are expanded in place
(`mirl.ir.function.Inlining.always`), given in a build that runs the inliner. one is given per caller, callee and
source position, of a call that still stands once the schedule has run (`mirl.pass.driver`): one a later pass found
never runs, one in a function erased with its last call and one in another module's body read to inline it give none,
and neither does a call of a function held to constant time from one that is not, where it stays a call by its own
declaration

| Field | Type | |
| :--- | :--- | :--- |
| `caller` | `Function` | the function holding the call |
| `callee` | `Function` | the function it calls |
| `location` | `opt[Location]` | the call's source location, none in a module lowered without debug information |
| `why` | `Barred` | why it stays a call |

### Warning

```mach
pub tag Warning: u8 {
    unheld:     mirl.ct.Unheld;
    scalarized: Scalarized;
    unexpanded: Unexpanded;
}
```

one warning a compilation gave

| Case | Payload | |
| :--- | :--- | :--- |
| `unheld` | `mirl.ct.Unheld` | a soft constant-time function on a set that guarantees no instruction's timing, compiled with its timing not held |
| `scalarized` | `Scalarized` | a vector operation of the source taken lane by lane |
| `unexpanded` | `Unexpanded` | a call left of a function that states its calls are expanded in place |

