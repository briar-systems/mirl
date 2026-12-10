#!/usr/bin/env python3
# mirl's ir corpus: every file under test/ir compiles, unoptimised and optimised, with
# every verifier and the allocation proof on, for the target its own statement names or
# for each target its header names. a file is a body that starts with its target
# statement and has no version statement, so the run puts the library's own,
# `mirl "<mirl --version>";`, before a copy of it.
#
#   test/run.py [--mirl <path>] [--jobs <n>] [filter...]
#
# a filter is a substring of a file's path. output goes to test/out, which must not be
# shared with another run at once.
# a `# targets:` line in a file's header names the targets it compiles for instead of its
# own, as `-t` spells them, `own` naming its own, as a case the walk of constant-time code
# must accept on each architecture that runs it at emission.
# a `# flags:` line adds its words to every compile of the file.
# a `# refuse:` line states that every compile of the file is refused, its error blocks on
# stderr, their lines joined by spaces, holding the line's text, as a case the walk of
# constant-time code must refuse on each target it names.
# an `# emits:` line names mnemonics the listing of every compile of the file holds, and a
# `# never:` line mnemonics none holds, as a case the selection must or must not take on the
# targets the file compiles for.
# exit 0: nothing failed.
import argparse, concurrent.futures, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# the two states of a build, as `mirl compile` spells them
STATES = (('off', ['--no-optimize']), ('on', ['--optimize']))


def header(path):
    # the leading `# key: value` comment lines after a file's target statement
    out = {}
    lines = open(path, encoding='utf-8').read().splitlines()
    for line in lines[1:]:
        m = re.match(r'#\s*([a-z]+):\s*(.*\S)\s*$', line)
        if not m:
            break
        out[m.group(1)] = m.group(2)
    return out


def said_of(stderr):
    # the lines of the error blocks on stderr, each stripped: a block runs from its headline at
    # the margin to the blank line after it, and a warning's block is left out
    out, warning = [], False
    for line in stderr.splitlines():
        if not line.strip():
            warning = False
            continue
        if not line[0].isspace():
            warning = line.startswith('warning')
        if not warning:
            out.append(line.strip())
    return out


def mnemonics(path):
    # the mnemonic of every instruction line of a listing
    out = set()
    for line in open(path, encoding='utf-8'):
        if line[:1].isspace():
            word = line.split(None, 1)[0] if line.strip() else ''
            if word and not word.startswith('.'):
                out.add(word)
    return out


def corpus():
    found = []
    for d, _, fs in os.walk(os.path.join(HERE, 'ir')):
        found += [os.path.join(d, f) for f in fs if f.endswith('.mirl')]
    return sorted(found)


def one(cfg, version, path):
    # every compile of one file, a line per failure
    rel = os.path.relpath(path, HERE)
    name = rel[:-len('.mirl')].replace(os.sep, '-')
    out = os.path.join(HERE, 'out', 'ir')
    text = os.path.join(out, name + '.mirl')
    with open(text, 'w', encoding='utf-8') as f:
        f.write(f'mirl "{version}";\n' + open(path, encoding='utf-8').read())
    h = header(path)
    targets = [None if t == 'own' else t for t in h.get('targets', '').replace(',', ' ').split()] or [None]
    fails, done = [], 0
    for t in targets:
        for state, words in STATES:
            where = t or 'own'
            base = [cfg.mirl, 'compile', text, *words, '--verify', *h.get('flags', '').split()]
            if t:
                base += ['-t', t]
            cmd = base + ['-o', os.path.join(out, f'{name}.{where}.{state}.o')]
            p = subprocess.run(cmd, capture_output=True, text=True)
            done += 1
            said = said_of(p.stderr)
            refuse = h.get('refuse')
            if refuse is not None:
                if p.returncode == 0:
                    fails.append(f'{rel} [{where}, {state}] compiled, where it must be refused: {refuse}')
                elif refuse not in ' '.join(said):
                    fails.append(f'{rel} [{where}, {state}] refused without `{refuse}`: ' + ' '.join(said[:3]))
            elif p.returncode != 0:
                fails.append(f'{rel} [{where}, {state}] exit {p.returncode}: ' + ' '.join(said[:3]))
            elif 'emits' in h or 'never' in h:
                listing = os.path.join(out, f'{name}.{where}.{state}.s')
                q = subprocess.run(base + ['--emit', 'asm', '-o', listing], capture_output=True, text=True)
                if q.returncode != 0:
                    fails.append(f'{rel} [{where}, {state}] listing exit {q.returncode}: ' + ' '.join(said_of(q.stderr)[:3]))
                    continue
                held = mnemonics(listing)
                missing = [m for m in h.get('emits', '').split() if m not in held]
                present = [m for m in h.get('never', '').split() if m in held]
                if missing:
                    fails.append(f'{rel} [{where}, {state}] listing lacks ' + ' '.join(missing))
                if present:
                    fails.append(f'{rel} [{where}, {state}] listing holds ' + ' '.join(present))
    return done, fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mirl', default=os.path.join(ROOT, 'out', 'linux-x86_64', 'debug', 'bin', 'mirl'))
    ap.add_argument('--jobs', type=int, default=os.cpu_count() or 1)
    ap.add_argument('filter', nargs='*')
    cfg = ap.parse_args()
    if not os.path.isfile(cfg.mirl):
        sys.exit(f'{cfg.mirl} is not built: mach build . -a cli')
    version = subprocess.run([cfg.mirl, '--version'], capture_output=True, text=True).stdout.strip()
    os.makedirs(os.path.join(HERE, 'out', 'ir'), exist_ok=True)
    files = [p for p in corpus() if not cfg.filter or any(f in p for f in cfg.filter)]
    fails, done = [], 0
    with concurrent.futures.ThreadPoolExecutor(cfg.jobs) as pool:
        for n, f in pool.map(lambda p: one(cfg, version, p), files):
            done += n
            fails += f
    print(f'ir: {len(files)} files, {done} compiles, {len(fails)} failed')
    for f in fails:
        print('FAIL ' + f)
    print(f'{len(fails)} failed' if fails else 'ok')
    sys.exit(1 if fails else 0)


main()
