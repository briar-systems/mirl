[mirl](../README.md) / [debug](README.md) / **producer**

# mirl.debug.producer

what a debug producer declares: the kinds of location it writes

a producer is one row, and its kinds are read from the row and never from
which format it writes, so a new producer is a new row.

Source: [`src/debug/producer.mach`](../../../src/debug/producer.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Producer`](#producer) | `rec` | one debug producer |
| [`Error`](#error) | `tag` | why a producer refused a location |

| Functions | |
| :--- | :--- |
| [`admit`](#admit) | whether a producer writes a location, every piece of it included |

---

## Types

### Producer

```mach
pub rec Producer {
    name:   str;
    writes: Kinds;
}
```

one debug producer

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name in a diagnostic |
| `writes` | `Kinds` | the kinds of location it writes |

### Error

```mach
pub tag Error: u8 {
    unwritten: Kind;
    nested;
}
```

why a producer refused a location

| Case | Payload | |
| :--- | :--- | :--- |
| `unwritten` | `Kind` | a location, or a piece of one, of a kind it does not write |
| `nested` |  | a piece that is itself pieces |

## Functions

### admit

```mach
pub fun admit(p: *Producer, l: Where) err[Error]
```

whether a producer writes a location, every piece of it included

| Parameter | |
| :--- | :--- |
| `p` | the producer |
| `l` | the location |
| **returns** | ok, or the kind it does not write, or a piece that is itself pieces |

