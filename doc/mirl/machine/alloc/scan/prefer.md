[mirl](../../../README.md) / [machine](../../README.md) / [alloc](../README.md) / [scan](README.md) / **prefer**

# mirl.machine.alloc.scan.prefer

the locations a bundle prefers, ahead of any free one: the one its copies name, the one a bundle of its preference
group went to, or one its group claims, and the locations its group is better kept out of (doc/machine/scan.md)

Source: [`src/machine/alloc/scan/prefer.mach`](../../../../../src/machine/alloc/scan/prefer.mach)

| Functions | |
| :--- | :--- |
| [`hinted`](#hinted) | the location copies of a bundle's members name, free for the bundle and of its classes, the location whose copies weigh most in all first, so a location both ends of more copies name wins over one only the heaviest names, then the earliest copy, then the lowest location |
| [`preferences`](#preferences) | join every two bundles a copy or parallel copy names a value of each of in one preference group, and each destination whose tie the walk chooses with each register it may tie, so they are made where it is wanted |
| [`claim`](#claim) | list each location's claims, the bundles a copy of whose members names the location as a register, and each preference group's claimed locations |
| [`wanted`](#wanted) | the lowest location a bundle's preference group claims, free for it, of its classes, standing and claimed by no bundle not yet placed that it meets, so a value copied on to a register through a chain of copies is made there |
| [`claimed`](#claimed) | whether a bundle not yet placed that meets a bundle claims storage a register of its group from a location shares, so the bundle there would leave that one's copy to stay |
| [`list_placed`](#list_placed) | put a placed bundle on its group's list, once, and its location among the group's spots |
| [`unlist`](#unlist) | weigh the spot of an evicted bundle's location again over the placed bundles of its group still holding it, or give it up when none does |
| [`kin`](#kin) | list each preference group's bundles, and mark no location of any read for `forsaken` yet |
| [`forsaken`](#forsaken) | whether a location is held over some bundle of a bundle's preference group, as a call's clobber holds every location it does not preserve over a member live across the call |
| [`grouped`](#grouped) | the location of a placed bundle of a bundle's preference group, read from the group's spots, free for it, of its classes and standing, the heaviest such bundle first, then the lowest location |

---

## Functions

### hinted

```mach
pub fun hinted(s: *Scan, b: u32, key: u32) res[u32, Error]
```

the location copies of a bundle's members name, free for the bundle and of its classes, the location whose copies
weigh most in all first, so a location both ends of more copies name wins over one only the heaviest names, then
the earliest copy, then the lowest location. a copy the fuse stage joins with the row beside it costs nothing
wherever the bundle goes, so it names none

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| `key` | the key of the class of its first member |
| **returns** | the location, NONE for none, or the allocator's refusal |

### preferences

```mach
pub fun preferences(s: *Scan)
```

join every two bundles a copy or parallel copy names a value of each of in one preference group, and each
destination whose tie the walk chooses with each register it may tie, so they are made where it is wanted

| Parameter | |
| :--- | :--- |
| `s` | the scan, every bundle its own group |

### claim

```mach
pub fun claim(s: *Scan) err[Error]
```

list each location's claims, the bundles a copy of whose members names the location as a register, and each
preference group's claimed locations

| Parameter | |
| :--- | :--- |
| `s` | the scan, its preference groups joined |
| **returns** | ok, or the allocator's refusal |

### wanted

```mach
pub fun wanted(s: *Scan, b: u32, key: u32) u32
```

the lowest location a bundle's preference group claims, free for it, of its classes, standing and claimed by no
bundle not yet placed that it meets, so a value copied on to a register through a chain of copies is made there

| Parameter | |
| :--- | :--- |
| `s` | the scan, its claims listed |
| `b` | the bundle |
| `key` | the key of the class of its first member |
| **returns** | the location, NONE for none |

### claimed

```mach
pub fun claimed(s: *Scan, b: u32, at: u32) bool
```

whether a bundle not yet placed that meets a bundle claims storage a register of its group from a location shares,
so the bundle there would leave that one's copy to stay. no bundle starts before `b`'s while `b` is not placed, so
the claims of bundles that start within `b`'s segments are the only ones that may meet it

| Parameter | |
| :--- | :--- |
| `s` | the scan, its claims listed |
| `b` | the bundle |
| `at` | the location |
| **returns** | whether it is claimed |

### list_placed

```mach
pub fun list_placed(s: *Scan, b: u32) err[Error]
```

put a placed bundle on its group's list, once, and its location among the group's spots

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle, its location set |
| **returns** | ok, or the allocator's refusal |

### unlist

```mach
pub fun unlist(s: *Scan, w: u32)
```

weigh the spot of an evicted bundle's location again over the placed bundles of its group still holding it, or give
it up when none does

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `w` | the bundle evicted |

### kin

```mach
pub fun kin(s: *Scan) err[Error]
```

list each preference group's bundles, and mark no location of any read for `forsaken` yet

| Parameter | |
| :--- | :--- |
| `s` | the scan, its preference groups joined |
| **returns** | ok, or the allocator's refusal |

### forsaken

```mach
pub fun forsaken(s: *Scan, b: u32, at: u32) bool
```

whether a location is held over some bundle of a bundle's preference group, as a call's clobber holds every
location it does not preserve over a member live across the call. the bundle placed there leaves that member's
copies to stay, since the member cannot follow it, so the group is better kept in a location every member may hold.
each location is read once per group

| Parameter | |
| :--- | :--- |
| `s` | the scan, its groups listed (`kin`) |
| `b` | the bundle |
| `at` | the location |
| **returns** | whether the group is better kept out of it |

### grouped

```mach
pub fun grouped(s: *Scan, b: u32, key: u32) u32
```

the location of a placed bundle of a bundle's preference group, read from the group's spots, free for it, of its
classes and standing, the heaviest such bundle first, then the lowest location

| Parameter | |
| :--- | :--- |
| `s` | the scan |
| `b` | the bundle |
| `key` | the key of the class of its first member |
| **returns** | the location, NONE for none |

