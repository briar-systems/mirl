[mirl](README.md) / **pure**

# mirl.pure

the check of a function stated pure (`mirl.ir.function.Fact.pure`): its body reads and writes no memory outside its
frame, as the one effects inference finds it (`mirl.opt.effects.impure`)

a declaration with a body in the unit that states pure is checked, whatever the build, ahead of every row that may
move code: a front end states the fact of a function its source gives to a pure function type, and the build is
refused naming the first access or call of the body that reaches outside the frame, a write before a read. a
declaration with no body in the unit is trusted, as every fact of a declaration is

Source: [`src/pure.mach`](../../src/pure.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `PURE` | `Pass` | `Pass{...}` | the check of the module, as the schedule runs it |

