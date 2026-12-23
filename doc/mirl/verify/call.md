[mirl](../README.md) / [verify](README.md) / **call**

# mirl.verify.call

the rule on calls: a call states the signature its callee declares

a call through the address of a function of the module is a call whose callee
is known. the signature it states must name the callee's convention row and
give its named parameters and its results the callee's types and extensions,
since the caller places, passes and extends by the one and the callee reads
by the other. a call naming every argument passes exactly the callee's
parameters. a call of a callee that declares itself variadic names the
callee's parameters and passes the rest unnamed, so it states a named count
equal to the callee's parameter count and any arguments after them, and names
no fewer, since the convention places a variadic call apart from any other. a
call through any other address has no callee to agree with, and one that
states a variadic type still states where its unnamed arguments start. a
variadic function is always another module's, a c function's, as a mach
function takes no unnamed arguments at run time, so a function with a body is
never one.

Source: [`src/verify/call.mach`](../../../src/verify/call.mach)

| Functions | |
| :--- | :--- |
| [`calls`](#calls) | no function with a body is variadic, every call whose callee is a function of the module states that function's convention row, types and extensions, and every call of a variadic type states where its unnamed arguments start |

---

## Functions

### calls

```mach
pub fun calls(run: *Run) err[Error]
```

no function with a body is variadic, every call whose callee is a function of
the module states that function's convention row, types and extensions, and
every call of a variadic type states where its unnamed arguments start

