[mirl](../README.md) / [legal](README.md) / **truncation**

# mirl.legal.truncation

float truncation: a conversion of a float to an integer on a target whose
conversion does not saturate is handed only a value within the integer's
bounds, and the bound or zero is chosen for every other

the ir gives `ftoi.s` and `ftoi.u` one meaning on every target: toward zero,
saturating at the integer's bounds, and zero for a nan. a target whose
conversion leaves a value past the bounds or a nan undefined, as spir-v's,
would give another, so the pass states the saturation in the ir, where the
optimisations after it fold a bound a constant decides and share what two
conversions of one value make. a target whose conversion, or the sequence its
selection makes of it, saturates as the ir states is left as it stands.

a value strictly between the bounds' powers of two, the integer's range
widened to the next whole number past each end, converts, and only it reaches
the conversion: the largest integer is seldom a float, so a clamp to a float
below it would give a smaller one. whether a value converts is one condition:
the compare against the lower bound where the one against the upper holds,
and that one where it does not, a select, so no arithmetic on conditions is
made. it decides both what the conversion is handed, the value or zero, and
what the result is, the conversion or the saturated integer: the greatest for
a value at or past the upper power, the least for one at or past the lower,
and zero for a nan, which no ordered compare holds of. the least unsigned
integer is zero, so an unsigned conversion makes no compare or select for its
lower bound beyond the one that decides whether the value converts. the
result is chosen by that one condition, and not by a select for each bound
laid over the conversion, since a loop of conversions of the second shape was
measured 7% slower on one driver (#933). a power of two past the format's
largest finite number is its infinity, which every finite value lies below. a
vector converts lane by lane against bounds in every lane.

the pass runs once over a function: a conversion it makes is the bounded one,
so a second run would bound it again.

the bounding is compares, selects and the conversion, with no branch
and no memory access, so it keeps constant time. a result keeps its secrecy
by the secrecy of the instructions it is made of.

Source: [`src/legal/truncation.mach`](../../../src/legal/truncation.mach)

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TRUNCATION` | `Pass` | `Pass{...}` | the pass: it adds instructions in front of the conversions it rebuilds and never touches an edge or a block |

