[mirl](../README.md) / [cli](README.md) / **diagnostic**

# mirl.cli.diagnostic

the program's own causes beside mirl's failures: why the host refused a file or a write

Source: [`src/cli/diagnostic.mach`](../../../src/cli/diagnostic.mach)

| Functions | |
| :--- | :--- |
| [`fs_cause`](#fs_cause) | the host's reason a filesystem operation was refused |
| [`write_cause`](#write_cause) | the host's reason a write was refused |
| [`unwritten_output`](#unwritten_output) | a refusal to write standard output, with the host's reason |

---

## Functions

### fs_cause

```mach
pub fun fs_cause(e: std.filesystem.FsError) str
```

the host's reason a filesystem operation was refused

### write_cause

```mach
pub fun write_cause(e: std.io.writer.WriteError) str
```

the host's reason a write was refused

### unwritten_output

```mach
pub fun unwritten_output(o: *Out, e: std.io.writer.WriteError)
```

a refusal to write standard output, with the host's reason

