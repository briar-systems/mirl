[mirl](../../../README.md) / [target](../../README.md) / [register](../README.md) / **aarch64**

# mirl.target.register.aarch64

| Module | |
| :--- | :--- |
| [`abi`](abi.md) | the aarch64 calling conventions: aapcs64, apple's darwinpcs, windows' aapcs64win and arm64ec |
| [`axes`](axes.md) | the aarch64 rows of every axis a target is assembled from |
| [`frame`](frame.md) | the aarch64 frame code: the instructions of each move the frame makes |
| [`hook`](hook.md) | the guards and derived immediates the aarch64 table's rules need beyond a type test |
| [`lanes`](lanes.md) | the aarch64 lane rules: build, shuffle, extract, insert and the reductions beyond a sum, the guards they read and the immediates they compute |
| [`loop`](loop.md) | the aarch64 loops: the read-modify-writes the base set has no instruction for, each an exclusive pair, selected where lse is not admitted |
| [`lowpart`](lowpart.md) | aarch64's addresses in two halves: adrp forms the page and add its low twelve bits, which a load or store with a scaled unsigned offset takes instead, by the relocation of its own width |
| [`move`](move.md) | the aarch64 moves: the whole value of one register into another of its class |
| [`pair`](pair.md) | aarch64's load and store pairs: ldp and stp of w, x, s, d and q registers, whose signed seven bit offset counts accesses from the base, paired from the scaled and the unscaled single forms alike |
| [`routine`](routine.md) | the routines aarch64's declarations name, written in its own instructions |
| [`rules`](rules.md) | the aarch64 selection table: rules, constants and the classes that hold values |

