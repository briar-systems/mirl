#!/usr/bin/env bash
# the lane of the example programs. it runs locally and is never part of CI.
#
# usage: bash test/example.sh <run>
#
# <run> names a fresh directory out/example/<run>, which must not exist. mirl
# must be built: mach build . -a mirl. the qemu user emulator of every lane
# target must be on the path. the masc and mink programs are built from the
# files of the pulled dep/masc and dep/mink, over the rest of mirl's dep/, once
# per set of pins into out/example/tools/<pins>, with the compiler $MACH (mach
# by default). $MASC and $MINK name built ones instead.
#
# the input set is every test/example/*.mirl, each a body whose first line is
# its target statement and whose line "# exits <n>: ..." states the status its
# program exits with, and the __mirl_exit every start stub calls, which masc
# assembles for each lane target: test/example/exit-<arch>.masc where one is
# written for its architecture, test/example/exit.masc, RISC-V's, otherwise. the lane targets are the
# lines of test/lanes.sh, the one list of them. an
# example is built for each by a copy whose target statement spells that target's
# tuple, under the library's version statement, so an example states nothing a lane target lays out
# otherwise. for each example, each lane target and each state of the build,
# unoptimised and optimised, the lane checks:
#   - mirl compile writes its object
#   - mirl compile writes its listing, which masc assembles again. a byte
#     difference from mirl's object shows masc disassemble of both, diffed,
#     for reading only
#   - mink link links the object and the exit object into a static linux gnu
#     executable, which exits with the stated status under the lane's qemu
#
# the exit status is the number of checks that failed
set -u

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
repo=$(CDPATH= cd -- "$here/.." && pwd)

[ $# -eq 1 ] || { sed -n '2,/^[^#]/{/^#/p}' "$0" | sed 's/^# \{0,1\}//' >&2; exit 2; }

case "$(uname -s)/$(uname -m)" in
    Linux/x86_64)  host_dir=linux-x86_64 ;;
    Linux/aarch64) host_dir=linux-aarch64 ;;
    *) echo "example.sh: the lane runs on a linux host" >&2; exit 2 ;;
esac
mirl=$repo/out/$host_dir/debug/bin/mirl
[ -x "$mirl" ] || { echo "example.sh: $mirl is not built, run: mach build . -a mirl" >&2; exit 2; }
# the examples are bodies, and each copy states the library's own version
version=$("$mirl" --version)

out=$repo/out/example/$1
[ -e "$out" ] && { echo "example.sh: $out exists, name a fresh run" >&2; exit 2; }
mkdir -p "$out" || exit 2

# each lane target: its spelling as -t takes it, its architecture, system and
# environment in mink's catalog, its baseline as masc's selection and its
# convention, which masc reads together, mink links for the target under the
# environment and convention, and qemu-<arch> runs
. "$here/lanes.sh"
[ -n "$lanes" ] || { echo "example.sh: test/lanes.sh names no target" >&2; exit 2; }
while read -r _ arch _ _ _ _; do
    command -v "qemu-$arch" >/dev/null || { echo "example.sh: qemu-$arch is not on the path" >&2; exit 2; }
done <<<"$lanes"

# the dependencies the pinned dependency `$1` reaches, directly or through
# another, each by its id in mirl's own dep/, which must hold it
reach() {
    local todo=$1 seen=" " id d
    while [ -n "$todo" ]; do
        set -- $todo
        id=$1
        shift
        todo="$*"
        [ -f "$repo/dep/$id/mach.toml" ] || { echo "example.sh: dep/$id is not in mirl's dep/" >&2; return 1; }
        for d in $(sed -n 's/^\[dep\.\([^]]*\)\]$/\1/p' "$repo/dep/$id/mach.toml"); do
            case "$seen" in
                *" $d "*) ;;
                *) seen="$seen$d " todo="$todo $d" ;;
            esac
        done
    done
    echo $seen
}

# a shadow project of the pinned dependency `$1` in `$2`: its files as dep pull
# left them, with every dependency it reaches declared as a path into mirl's
# own dep/, since a pulled dependency holds no dep/ of its own and its
# dependencies resolve at the shadow's root
shadow() {
    local reached d
    reached=$(reach "$1") || return 1
    mkdir -p "$2" || return 1
    cp -R "$repo/dep/$1/." "$2" || return 1
    awk '
        /^\[dep\./ { skip = 1; next }
        /^\[/ { skip = 0 }
        !skip { print }' "$repo/dep/$1/mach.toml" >"$2/mach.toml" || return 1
    for d in $reached; do
        printf '\n[dep.%s]\npath = "%s"\n' "$d" "$repo/dep/$d" >>"$2/mach.toml" || return 1
    done
    "${MACH:-mach}" dep pull "$2" >/dev/null
}

# build the artifact `$2` of the pinned dependency `$1` into the tools of these
# pins, the program's path on stdout
tool() {
    local dir=$tools/$1
    if [ ! -x "$dir/out/$host_dir/debug/bin/$3" ]; then
        shadow "$1" "$dir" >&2 || { echo "example.sh: the shadow of dep/$1 was not made" >&2; return 1; }
        "${MACH:-mach}" build "$dir" -a "$2" >&2 || { echo "example.sh: dep/$1 -a $2 does not build" >&2; return 1; }
    fi
    echo "$dir/out/$host_dir/debug/bin/$3"
}

# the pins mirl's manifest states, which dep pull realized in dep/
pins=$(sed -n 's/^pin = "\([0-9a-f]\{12\}\).*/\1/p' "$repo/mach.toml" | tr -d '\n')
[ -n "$pins" ] || { echo "example.sh: mach.toml states no pin" >&2; exit 2; }
tools=$repo/out/example/tools/$pins
masc=${MASC:-$(tool masc masc masc)} || exit 2
mink=${MINK:-$(tool mink mink mink)} || exit 2

fails=0
fail() { echo "FAIL $1: $2"; fails=$((fails + 1)); }

# build and run the example `$1` at `$2` for the lane target `$3`, which masc
# reads as `$4`, mink link links under the flags `$5` and `$6` runs, into
# `$7`, its target statement `$8`, in the state `$9` under the mirl flag `${10}`
example() {
    local state=$9 flag=${10}
    local name="$1 $state" src=$2 target=$3 masc_as=$4 link=$5 qemu=$6 dir=$7 line=$8
    local at="$dir/$1.$state"
    local expect status
    expect=$(sed -n 's/^# exits \([0-9][0-9]*\):.*/\1/p' "$src")
    if [ -z "$expect" ]; then
        fail "$target $name" "states no exit status"
        return
    fi
    { printf 'mirl "%s";\n%s\n' "$version" "$line"; tail -n +2 "$src"; } >"$at.mirl"
    src=$at.mirl
    if ! "$mirl" compile "$src" "$flag" --verify --emit obj -o "$at.o" >"$at.emit" 2>&1; then
        fail "$target $name" "mirl compile refuses it: $(cat "$at.emit")"
        return
    fi
    if ! "$mirl" compile "$src" "$flag" --verify --emit asm -o "$at.masc" >"$at.emit" 2>&1; then
        fail "$target $name" "mirl compile refuses its listing: $(cat "$at.emit")"
        return
    fi
    if ! "$masc" assemble "$at.masc" $masc_as -q -o "$at.rt.o" 2>"$at.as"; then
        fail "$target $name" "masc refuses the listing: $(cat "$at.as")"
        return
    fi
    if ! cmp -s "$at.o" "$at.rt.o"; then
        "$masc" disassemble "$at.o" $masc_as >"$at.dis" 2>&1
        "$masc" disassemble "$at.rt.o" $masc_as >"$at.rt.dis" 2>&1
        echo "note $target $name: the reassembled object differs in bytes, masc disassemble of mirl's and of the reassembled, diffed:"
        diff -u "$at.dis" "$at.rt.dis"
    fi
    if ! "$mink" link "$at.o" "$dir/exit.o" -o "$at" $link -q 2>"$at.link"; then
        fail "$target $name" "the link is refused: $(cat "$at.link")"
        return
    fi
    chmod +x "$at"
    "$qemu" "$at"
    status=$?
    if [ "$status" != "$expect" ]; then
        fail "$target $name" "exits $status, not $expect"
        return
    fi
    echo "ok   $target $name"
}

while read -r -u 3 target arch system env isa abi; do
    line="target { arch: \"$arch\", sys: \"$system\", env: \"$env\", abi: \"$abi\", isa: \"$isa\" };"
    masc_as="-t $target --env $env --isa $isa --abi $abi"
    link="--kind bin --linkage static -t $target --env $env --abi $abi"
    qemu=qemu-$arch
    dir=$out/$target
    mkdir -p "$dir" || exit 2
    exit_s=$here/example/exit.masc
    [ -f "$here/example/exit-$arch.masc" ] && exit_s=$here/example/exit-$arch.masc
    if ! "$masc" assemble "$exit_s" $masc_as -q -o "$dir/exit.o" 2>"$dir/exit.as"; then
        fail "$target exit" "masc refuses ${exit_s#$repo/}: $(cat "$dir/exit.as")"
        continue
    fi
    for src in "$here"/example/*.mirl; do
        name=$(basename "$src" .mirl)
        if ! head -n 1 "$src" | grep -qx 'target { arch: "[^"]*", sys: "[^"]*", env: "[^"]*", abi: "[^"]*", isa: "[^"]*" };'; then
            fail "$target $name" "its first line is no target statement"
            continue
        fi
        example "$name" "$src" "$target" "$masc_as" "$link" "$qemu" "$dir" "$line" off --no-optimize
        example "$name" "$src" "$target" "$masc_as" "$link" "$qemu" "$dir" "$line" on --optimize
    done
done 3<<<"$lanes"
echo "$fails failed"
exit $fails
