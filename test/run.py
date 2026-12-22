#!/usr/bin/env python3
# mirl's ir corpus: every file under test/ir compiles, unoptimised and optimised, with
# every verifier and the allocation proof on, for the target its own statement names or
# for each target its header names. a file is a body that starts with its target
# statement and has no version statement, so the run puts the library's own,
# `mirl "<mirl --version>";`, before a copy of it.
#
#   test/run.py [--mirl <path>] [--jobs <n>] [--digests <path>] [--no-spirv-val] [filter...]
#
# a filter is a substring of a file's path. output goes to test/out, which each run empties, so
# two runs must not share it at once.
# --digests writes the digest of every file the compiles wrote, a line each in one order, which is
# the same on every host.
# --no-spirv-val leaves the SPIR-V modules unvalidated and unlisted, for a host whose modules are held to the
# digests of one that validates them.
# a file's header is the unbroken run of `# key: value` lines under its target statement, each a key below stated
# once. a key the run does not know, a key stated twice or without a value, and a known key anywhere after the header
# all fail the run before anything compiles.
# a `# targets:` line in a file's header names the targets it compiles for instead of its
# own, as `-t` spells them, `own` naming its own, as a case the walk of constant-time code
# must accept on each architecture that runs it at emission.
# a `# flags:` line adds its words to every compile of the file.
# a `# reformats:` line states that the file reads back from what `mirl fmt` prints of it: the
# printed text formats to itself, and every compile takes it in the file's place, so whatever
# the file states survives the printer and the reader.
# a `# refuse:` line states that every compile of the file is refused as input, exiting 1, its error blocks on
# stderr, their lines joined by spaces, holding the line's text, as a case the walk of
# constant-time code must refuse on each target it names.
# an `# emits:` line names mnemonics the listing of every compile of the file holds, and a
# `# never:` line mnemonics none holds, as a case the selection must or must not take on the
# targets the file compiles for.
# a `# shows:` line names fragments of instruction text, separated by `;`, each held by some
# instruction line of the listing of every compile, its spaces as the listing spaces them, as a
# case an operand's form must take, such as an address written back.
# a `# hides:` line names fragments of instruction text, separated by `;`, that no instruction
# line of any listing holds, as a form a case must not take.
# a `# once:` line names fragments of instruction text, separated by `;`, each held by exactly one
# instruction line of the listing of every compile, as a constant a case forms once.
# an `# omits:` line names fragments, separated by `;`, that no line of any listing holds, its
# directives and labels included, as a symbol a case must not define, such as a pooled constant.
# a `# converged:` line names fragments of instruction text, separated by `;`, each held by some instruction line of
# every SPIR-V listing and each line that holds one standing in no loop construct, as a barrier written after a loop,
# which the invocations that left it on different turns must all reach.
# a `# states:` line names fragments, separated by `;`, each held by some line of the listing of every compile, its
# directives and labels included and its spaces collapsed, as a source line's row a case must state.
# a `# bytes:` line names runs of bytes, in hex and separated by `;`, that the object of every
# compile holds, for a target that writes no listing, as wasm's encoding of a memarg's offset.
# a `# lacks:` line names runs of bytes the same way that the object of no compile holds, as the
# encoding of an instruction a case must not take.
# a `# remarks:` line names fragments, separated by `;`, each held by exactly one remark an optimised compile of the
# file with `--remarks` gives, its block's lines joined by spaces, and no other remark given, as the loads a store of
# their loop keeps there. an unoptimised compile gives none, and either writes the object it writes without them.
# a `# leaves:` line names fragments, separated by `;`, each held by some line of the ir an optimised compile of the
# file is left with, its spaces collapsed, as a debug entry an inliner must make.
# every SPIR-V module a compile writes passes spirv-val. an object declares Linkage, which no
# consumer takes, so it is held to the universal rules of the version it declares, and a finished
# module to its target's environment with the facts that environment holds and the file's
# `--fact` flags state. an object that states an entry point is also built as the finished
# module, with the same flags, which must compile and pass. a refused compile writes no module. the listing of a
# SPIR-V module is spirv-dis's, whose lines start with a result, so a file asks for its fragments and no mnemonics.
# spirv-val and spirv-dis come from spirv-tools,
# which a run that compiles a file for SPIR-V needs.
# exit 0: nothing failed.
import argparse, concurrent.futures, hashlib, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# the two states of a build, as `mirl compile` spells them
STATES = (('off', ['--no-optimize']), ('on', ['--optimize']))

# the spirv-val flag each fact a vulkan consumer states turns on, as mink's catalog names the
# facts, None for one spirv-val takes from the environment alone
FACT_FLAGS = {
    'relaxed block layout': '--relax-block-layout',
    'uniformBufferStandardLayout': '--uniform-buffer-standard-layout',
    'shaderZeroInitializeWorkgroupMemory': None,
    'maintenance4': '--allow-localsizeid',
    'scalarBlockLayout': '--scalar-block-layout',
    'maintenance8': '--allow-offset-texture-operand',
}

# the keys a file's header may state, each told above
KEYS = frozenset(('targets', 'flags', 'reformats', 'refuse', 'emits', 'never', 'shows', 'hides', 'once', 'omits', 'converged',
                  'states', 'bytes', 'lacks', 'remarks', 'leaves'))

# the facts each vulkan environment holds, as mink's catalog states them. the host with no
# environment holds vulkan 1.3's
VULKAN_1_3 = ('relaxed block layout', 'uniformBufferStandardLayout', 'shaderZeroInitializeWorkgroupMemory', 'maintenance4')
VULKAN_ENVS = {
    'vulkan1.0': (),
    'vulkan1.1': ('relaxed block layout',),
    'vulkan1.2': ('relaxed block layout', 'uniformBufferStandardLayout'),
    'vulkan1.3': VULKAN_1_3,
    None: VULKAN_1_3,
}


def own_target(path):
    # the fields of a file's own target statement
    first = open(path, encoding='utf-8').readline()
    return dict(re.findall(r'(\w+):\s*"([^"]*)"', first))


def option(words, name):
    # the value of the last `name <value>` in words, or None
    out = None
    for i, w in enumerate(words[:-1]):
        if w == name:
            out = words[i + 1]
    return out


def spirv_module(path):
    # the version a SPIR-V module declares, as spirv-val spells its universal environment,
    # whether it declares Linkage and whether it states an entry point, or None where the file
    # holds no SPIR-V module
    data = open(path, 'rb').read()
    if len(data) < 20 or len(data) % 4:
        return None
    words = [int.from_bytes(data[i:i + 4], 'little') for i in range(0, len(data), 4)]
    if words[0] != 0x07230203:
        return None
    version, linkage, entry, i = f'spv{words[1] >> 16 & 0xff}.{words[1] >> 8 & 0xff}', False, False, 5
    while i < len(words):
        count, opcode = words[i] >> 16, words[i] & 0xffff
        if count == 0:
            return None
        # OpCapability Linkage
        linkage |= opcode == 17 and count == 2 and words[i + 1] == 5
        entry |= opcode == 15
        i += count
    return version, linkage, entry


def spirv_validation(module, path, t, flags):
    # the spirv-val arguments for a module a compile of path for t (None for its own target)
    # with flags wrote, or a string saying why none can be made. an object declares Linkage,
    # which no consumer takes, so it holds to the rules of its version alone, and a finished
    # module to its consumer's environment and the facts that environment and the flags state
    version, linkage, _ = module
    if linkage:
        return ['--target-env', version]
    sys_, env = (t.rpartition('-')[0], None) if t else (own_target(path).get('sys'), own_target(path).get('env'))
    env = option(flags, '--env') or env
    if sys_ != 'vulkan' or env not in VULKAN_ENVS:
        return f'spirv-val knows no environment for sys `{sys_}` env `{env}`'
    facts = list(VULKAN_ENVS[env]) + [flags[i + 1] for i, w in enumerate(flags[:-1]) if w == '--fact']
    words = ['--target-env', env or 'vulkan1.3']
    for f in facts:
        if f not in FACT_FLAGS:
            return f'spirv-val has no flag for the fact `{f}`'
        if FACT_FLAGS[f] and FACT_FLAGS[f] not in words:
            words.append(FACT_FLAGS[f])
    return words


def validate(cfg, path, t, flags, written):
    # the module a compile of path for t with flags wrote, once spirv-val accepts it, or a string
    # saying why it does not
    module = spirv_module(written)
    if module is None:
        return 'wrote no SPIR-V module'
    check = spirv_validation(module, path, t, flags)
    if isinstance(check, str):
        return check
    if cfg.no_spirv_val:
        return module
    v = subprocess.run([cfg.spirv_val, *check, written], capture_output=True, text=True)
    if v.returncode != 0:
        told = ' '.join(l.strip() for l in (v.stdout + v.stderr).splitlines() if l.strip())
        return f'spirv-val {" ".join(check)}: {told}'
    return module


def spirv_target(path, t):
    # whether a compile of path for t (None for its own target) is for SPIR-V
    return (t.rpartition('-')[2] if t else own_target(path).get('arch')) == 'spirv'


def targets_of(path):
    # the targets a file compiles for, None naming its own
    return [None if t == 'own' else t for t in header(path)[0].get('targets', '').replace(',', ' ').split()] or [None]


def header(path):
    # the values of a file's header by key, and a line for each comment that states a key wrongly
    out, wrong, inside = {}, [], True
    lines = open(path, encoding='utf-8').read().splitlines()
    for n, line in enumerate(lines[1:], 2):
        m = re.match(r'#\s*([a-z]+):(.*)$', line)
        key, value = (m.group(1), m.group(2).strip()) if m else (None, '')
        inside = inside and value != ''
        at = f'{os.path.relpath(path, HERE)}:{n}'
        if not inside:
            if key in KEYS:
                wrong.append(f'{at} `# {key}:` states nothing here: a key takes a value, in the header')
        elif key not in KEYS:
            wrong.append(f'{at} `# {key}:` is no header key')
        elif key in out:
            wrong.append(f'{at} `# {key}:` is stated twice')
        else:
            out[key] = value
    return out, wrong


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


def remarks_of(stderr):
    # the remark blocks on stderr, each its lines stripped and joined by spaces
    out, block = [], None
    for line in stderr.splitlines():
        if not line.strip():
            block = None
            continue
        if not line[0].isspace():
            block = [line.strip()] if line.startswith('remark') else None
            if block is not None:
                out.append(block)
        elif block is not None:
            block.append(line.strip())
    return [' '.join(' '.join(b).split()) for b in out]


def instructions(path):
    # the text of every instruction line of a listing, its spaces collapsed. spirv-dis starts a line at its first
    # column where the result's name fills the margin
    out = []
    for line in open(path, encoding='utf-8'):
        if (line[:1].isspace() or line.startswith('%')) and line.strip() and not line.strip().startswith('.'):
            out.append(' '.join(line.split()))
    return out


def looped(path):
    # the text of every instruction of a SPIR-V listing that stands in a loop construct: in a block its header
    # dominates and its merge block does not. the graph is structured, so dominance over the branches is enough
    out, block, blocks = [], None, {}
    for line in instructions(path):
        word = line.split(' = ')[-1].split()[0]
        if word == 'OpFunction':
            out += in_loops(blocks)
            blocks = {}
        elif word == 'OpLabel':
            block = blocks[line.split()[0]] = {'lines': [], 'next': [], 'merge': None}
        elif blocks:
            block['lines'].append(line)
            if word == 'OpLoopMerge':
                block['merge'] = line.split()[1]
            if word in ('OpBranch', 'OpBranchConditional', 'OpSwitch'):
                block['next'] = [w for w in line.split()[1:] if w.startswith('%')][word != 'OpBranch':]
    return out + in_loops(blocks)


def in_loops(blocks):
    # the lines of the blocks of one function that stand in a loop construct, by the sets of blocks each is
    # dominated by, narrowed to a fixed point
    if not blocks:
        return []
    entry = next(iter(blocks))
    over = {b: set(blocks) for b in blocks}
    over[entry] = {entry}
    moved = True
    while moved:
        moved = False
        for b in blocks:
            before = [over[p] for p in blocks if b in blocks[p]['next']]
            if b == entry or not before:
                continue
            now = set.intersection(*before) | {b}
            moved |= now != over[b]
            over[b] = now
    held = lambda b: any(blocks[h]['merge'] and blocks[h]['merge'] not in over[b] for h in over[b])
    return [l for b in blocks if held(b) for l in blocks[b]['lines']]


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
    # every compile of one file, a line per failure. a compile runs where its input is, since a listing
    # names the input as it was given and must not hold the host's own path
    rel = os.path.relpath(path, HERE)
    name = rel[:-len('.mirl')].replace(os.sep, '-')
    out = os.path.join(HERE, 'out', 'ir')
    text = os.path.join(out, name + '.mirl')
    with open(text, 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'mirl "{version}";\n' + open(path, encoding='utf-8').read())
    h = header(path)[0]
    targets = targets_of(path)
    fails, done = [], 0
    if 'reformats' in h:
        printed = subprocess.run([cfg.mirl, 'fmt', name + '.mirl'], cwd=out, capture_output=True, text=True)
        if printed.returncode != 0:
            return 1, [f'{rel} fmt exit {printed.returncode}: ' + ' '.join(said_of(printed.stderr)[:3])]
        with open(text, 'w', encoding='utf-8', newline='\n') as f:
            f.write(printed.stdout)
        again = subprocess.run([cfg.mirl, 'fmt', name + '.mirl'], cwd=out, capture_output=True, text=True)
        if again.returncode != 0:
            return 1, [f'{rel} fmt of its own text exit {again.returncode}: ' + ' '.join(said_of(again.stderr)[:3])]
        if again.stdout != printed.stdout:
            return 1, [f'{rel} fmt of its own text changed it']
    for t in targets:
        for state, words in STATES:
            where = t or 'own'
            base = [cfg.mirl, 'compile', name + '.mirl', *words, '--verify', *h.get('flags', '').split()]
            if t:
                base += ['-t', t]
            obj = os.path.join(out, f'{name}.{where}.{state}.o')
            cmd = base + ['-o', obj]
            p = subprocess.run(cmd, cwd=out, capture_output=True, text=True)
            done += 1
            said = said_of(p.stderr)
            refuse = h.get('refuse')
            if refuse is not None:
                if p.returncode == 0:
                    fails.append(f'{rel} [{where}, {state}] compiled, where it must be refused: {refuse}')
                elif p.returncode != 1:
                    fails.append(f'{rel} [{where}, {state}] exit {p.returncode}, where refused input exits 1: ' + ' '.join(said[:3]))
                elif refuse not in ' '.join(said):
                    fails.append(f'{rel} [{where}, {state}] refused without `{refuse}`: ' + ' '.join(said[:3]))
                continue
            if p.returncode != 0:
                fails.append(f'{rel} [{where}, {state}] exit {p.returncode}: ' + ' '.join(said[:3]))
                continue
            flags = h.get('flags', '').split()
            if spirv_target(path, t) and option(flags, '--emit') in (None, 'obj', 'exe'):
                module = validate(cfg, path, t, flags, obj)
                if isinstance(module, str):
                    fails.append(f'{rel} [{where}, {state}] {module}')
                elif module[1] and module[2]:
                    # an object with an entry point is also built as the finished module a consumer takes
                    image = os.path.join(out, f'{name}.{where}.{state}.spv')
                    q = subprocess.run(base + ['--emit', 'exe', '-o', image], cwd=out, capture_output=True, text=True)
                    if q.returncode != 0:
                        fails.append(f'{rel} [{where}, {state}] image exit {q.returncode}: ' + ' '.join(said_of(q.stderr)[:3]))
                    else:
                        told = validate(cfg, path, t, flags, image)
                        if isinstance(told, str):
                            fails.append(f'{rel} [{where}, {state}] image {told}')
            if 'remarks' in h:
                marked = os.path.join(out, f'{name}.{where}.{state}.remarked.o')
                q = subprocess.run(base + ['--remarks', '-o', marked], cwd=out, capture_output=True, text=True)
                given = remarks_of(q.stderr)
                if q.returncode != 0:
                    fails.append(f'{rel} [{where}, {state}] remarks exit {q.returncode}: ' + ' '.join(said_of(q.stderr)[:3]))
                    continue
                if open(marked, 'rb').read() != open(obj, 'rb').read():
                    fails.append(f'{rel} [{where}, {state}] the object differs with remarks asked')
                if state != 'on':
                    if given:
                        fails.append(f'{rel} [{where}, {state}] gave remarks: ' + '; '.join(given))
                else:
                    asked = [' '.join(f.split()) for f in h['remarks'].split(';') if f.strip()]
                    unmet = [f for f in asked if sum(f in g for g in given) != 1]
                    if unmet:
                        fails.append(f'{rel} [{where}, {state}] no one remark holds ' + '; '.join(unmet))
                    if len(given) != len(asked):
                        fails.append(f'{rel} [{where}, {state}] gave {len(given)} remarks, not {len(asked)}: ' + '; '.join(given))
            if 'leaves' in h and state == 'on':
                left = os.path.join(out, f'{name}.{where}.{state}.ir')
                q = subprocess.run(base + ['--emit', 'ir', '-o', left], cwd=out, capture_output=True, text=True)
                if q.returncode != 0:
                    fails.append(f'{rel} [{where}, {state}] ir exit {q.returncode}: ' + ' '.join(said_of(q.stderr)[:3]))
                    continue
                lines = [' '.join(line.split()) for line in open(left, encoding='utf-8')]
                absent = [f for f in (' '.join(x.split()) for x in h['leaves'].split(';')) if f and not any(f in l for l in lines)]
                if absent:
                    fails.append(f'{rel} [{where}, {state}] ir leaves no ' + '; '.join(absent))
            if 'bytes' in h:
                held = open(obj, 'rb').read()
                lost = [r.strip() for r in h['bytes'].split(';') if r.strip() and bytes.fromhex(r.strip()) not in held]
                if lost:
                    fails.append(f'{rel} [{where}, {state}] object holds no ' + '; '.join(lost))
            if 'lacks' in h:
                held = open(obj, 'rb').read()
                found = [r.strip() for r in h['lacks'].split(';') if r.strip() and bytes.fromhex(r.strip()) in held]
                if found:
                    fails.append(f'{rel} [{where}, {state}] object holds ' + '; '.join(found))
            if 'emits' in h or 'never' in h or 'shows' in h or 'hides' in h or 'once' in h or 'omits' in h or 'converged' in h or 'states' in h:
                listing = os.path.join(out, f'{name}.{where}.{state}.s')
                if spirv_target(path, t):
                    if cfg.no_spirv_val:
                        continue
                    listing = os.path.join(HERE, 'out', 'dis', os.path.basename(listing))
                    q = subprocess.run([cfg.spirv_dis, '--no-color', '-o', listing, obj], capture_output=True, text=True)
                else:
                    q = subprocess.run(base + ['--emit', 'asm', '-o', listing], cwd=out, capture_output=True, text=True)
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
                lines = instructions(listing)
                absent = [f for f in (x.strip() for x in h.get('shows', '').split(';')) if f and not any(f in l for l in lines)]
                if absent:
                    fails.append(f'{rel} [{where}, {state}] listing shows no ' + '; '.join(absent))
                shown = [f for f in (x.strip() for x in h.get('hides', '').split(';')) if f and any(f in l for l in lines)]
                if shown:
                    fails.append(f'{rel} [{where}, {state}] listing shows ' + '; '.join(shown))
                counted = [f for f in (x.strip() for x in h.get('once', '').split(';')) if f and sum(f in l for l in lines) != 1]
                if counted:
                    fails.append(f'{rel} [{where}, {state}] listing shows other than once ' + '; '.join(counted))
                after = [f for f in (x.strip() for x in h.get('converged', '').split(';')) if f]
                inside = looped(listing) if after else []
                strayed = [f for f in after if any(f in l for l in inside) or not any(f in l for l in lines)]
                if strayed:
                    fails.append(f'{rel} [{where}, {state}] listing holds in a loop, or nowhere, ' + '; '.join(strayed))
                whole = open(listing, encoding='utf-8').read()
                held = [' '.join(line.split()) for line in whole.splitlines()]
                absent = [f for f in (x.strip() for x in h.get('states', '').split(';')) if f and not any(f in l for l in held)]
                if absent:
                    fails.append(f'{rel} [{where}, {state}] listing states no ' + '; '.join(absent))
                kept = [f for f in (x.strip() for x in h.get('omits', '').split(';')) if f and f in whole]
                if kept:
                    fails.append(f'{rel} [{where}, {state}] listing holds ' + '; '.join(kept))
    return done, fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mirl', default=os.path.join(ROOT, 'out', 'linux-x86_64', 'debug', 'bin', 'mirl'))
    ap.add_argument('--jobs', type=int, default=os.cpu_count() or 1)
    ap.add_argument('--digests')
    ap.add_argument('--no-spirv-val', action='store_true')
    ap.add_argument('filter', nargs='*')
    cfg = ap.parse_args()
    cfg.mirl = os.path.abspath(cfg.mirl)
    if not os.path.isfile(cfg.mirl):
        sys.exit(f'{cfg.mirl} is not built: mach build . -a mirl')
    version = subprocess.run([cfg.mirl, '--version'], capture_output=True, text=True).stdout.strip()
    out = os.path.join(HERE, 'out', 'ir')
    # what spirv-dis writes stays apart from what the compiles wrote, which is all the digests cover
    for d in (out, os.path.join(HERE, 'out', 'dis')):
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
    files = [p for p in corpus() if not cfg.filter or any(f in p for f in cfg.filter)]
    misheaded = [line for p in files for line in header(p)[1]]
    if misheaded:
        for line in misheaded:
            print('FAIL ' + line)
        sys.exit(f'{len(misheaded)} failed')
    cfg.spirv_val, cfg.spirv_dis = shutil.which('spirv-val'), shutil.which('spirv-dis')
    spirv = [p for p in files if 'refuse' not in header(p)[0] and any(spirv_target(p, t) for t in targets_of(p))]
    if spirv and not (cfg.spirv_val and cfg.spirv_dis) and not cfg.no_spirv_val:
        sys.exit(f'spirv-val or spirv-dis is not installed: {len(spirv)} files write SPIR-V, which spirv-tools validates and lists')
    fails, done = [], 0
    with concurrent.futures.ThreadPoolExecutor(cfg.jobs) as pool:
        for n, f in pool.map(lambda p: one(cfg, version, p), files):
            done += n
            fails += f
    if cfg.digests:
        with open(cfg.digests, 'w', encoding='utf-8', newline='\n') as f:
            for name in sorted(os.listdir(out)):
                f.write(hashlib.sha256(open(os.path.join(out, name), 'rb').read()).hexdigest() + f' {name}\n')
    print(f'ir: {len(files)} files, {done} compiles, {len(fails)} failed')
    for f in fails:
        print('FAIL ' + f)
    print(f'{len(fails)} failed' if fails else 'ok')
    sys.exit(1 if fails else 0)


main()
