"""Freeze a statement before proving it. Receipts are not a substitute for replay."""

from __future__ import annotations

from .models import Record

import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from .common import ROOT, need, sha

LIBRARY = ROOT / 'research/proofs'
PINS = ('lean-toolchain', 'lakefile.toml', 'lake-manifest.json')
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}


def axioms(report: str, name: str) -> list[str]:
    if report == f"'{name}' does not depend on any axioms":
        return []
    result = re.fullmatch(rf"'{re.escape(name)}' depends on axioms: \[([^\]]+)\]", report)
    if not result:
        raise ValueError(f'missing or unexpected axiom report: {report}')
    used = {item.strip() for item in result[1].split(',')}
    need(used <= ALLOWED, f'unapproved axioms: {used - ALLOWED}')
    return sorted(used)


def pins() -> dict[str, str]:
    return {name: sha((ROOT / name).read_bytes()) for name in PINS}


def fingerprint(folder: Path, versions: dict[str, str]) -> Record:
    return {'pins': versions, 'statement': sha((folder / 'Statement.lean').read_bytes()),
            'proof': sha((folder / 'Proof.lean').read_bytes())}


def check_environment() -> None:
    toolchain = (ROOT / 'lean-toolchain').read_text().strip()
    prefix = subprocess.check_output(['lean', '--print-prefix'], text=True).strip()
    expected = subprocess.check_output(['elan', 'which', 'lean'], text=True).strip()
    need(Path(expected).resolve() == Path(prefix).resolve() / 'bin/lean', 'wrong Lean executable')
    version = subprocess.check_output(['lean', '--version'], text=True)
    need(f"version {toolchain.split(':v')[-1]}," in version, 'wrong Lean release')
    for package in json.loads((ROOT / 'lake-manifest.json').read_text())['packages']:
        path = ROOT / '.lake/packages' / package['name']
        rev = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=path, text=True).strip()
        need(rev == package['rev'], f'wrong dependency: {path.name}')
        subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--'], cwd=path, check=True)


def compile_claim(folder: Path, prove: bool) -> list[str]:
    name = folder.name
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp) / name
        out.mkdir()
        env = dict(os.environ, LEAN_PATH=temp + os.pathsep + os.environ['LEAN_PATH'])
        cmd = ['lean', '--json', '-DwarningAsError=true', '-R', str(LIBRARY)]

        def lean(*args: str, source: str | None=None) -> list[str]:
            run = subprocess.run([*cmd, *args], input=source, capture_output=True, text=True,
                                 timeout=120, env=env, cwd=ROOT)
            need(run.returncode == 0, (run.stderr + run.stdout)[-1800:])
            return [json.loads(line)['data'] for line in run.stdout.splitlines()]

        for module in (['Statement', 'Proof'] if prove else ['Statement']):
            path = folder / f'{module}.lean'
            need(not re.search(r'\b(sorry|admit|axiom|native_decide)\b', path.read_text()),
                 f'forbidden escape or declaration in {path.name}')
            lean('-o', str(out / f'{module}.olean'), str(path))
        # The audit is a new module, never comments or diagnostics from the submission.
        target = f'{name}.claim'
        code = f'import {name}.Statement\n'
        if prove:
            code += f'import {name}.Proof\n'
        code += f'example : Prop := {target}\n#print axioms {target}\n'
        if prove:
            code += f'theorem audited : {target} := {name}.result\n#print axioms audited\n'
        reports = lean('--stdin', source=code)
        need(len(reports) == (2 if prove else 1), 'unexpected audit diagnostics')
        used = axioms(reports[0], target)
        return axioms(reports[1], 'audited') if prove else used


def save(path: Path, data: object) -> None:
    with path.open('x') as output:
        json.dump(data, output, indent=2, sort_keys=True)
        output.write('\n')


def check(name: str, action: str='index') -> int:
    need(isinstance(name, str) and re.fullmatch('[A-Z][A-Za-z0-9]*', name), 'use a simple Lean module name')
    folder = LIBRARY / name
    need(folder.is_dir(), 'unknown formal claim')
    need(folder.resolve() == folder and not any(p.is_symlink() for p in folder.iterdir()), 'symlink in proof')
    spec, proof = folder / 'Statement.lean', folder / 'Proof.lean'
    frozen, audit = folder / 'freeze.json', folder / 'audit.json'
    record = {'statement': sha(spec.read_bytes()), 'pins': pins()}
    if action == 'freeze':
        need(not proof.exists() and not audit.exists(), 'freeze before writing the proof')
        compile_claim(folder, False)
        save(frozen, record)
    need(json.loads(frozen.read_bytes()) == record, f'{name}: statement or toolchain changed')
    if action == 'verify':
        for file in (spec, frozen):
            rel = str(file.relative_to(ROOT))
            need(subprocess.check_output(['git', 'show', f'HEAD:{rel}'], cwd=ROOT) == file.read_bytes(),
                 'commit the freeze before verification')
        used = compile_claim(folder, True)
        save(audit, dict(fingerprint(folder, pins()), axioms=used))
    if not audit.exists():
        need(not proof.exists(), f'{name}: unverified proof; keep drafts outside the library')
        if action == 'replay':
            compile_claim(folder, False)
        return 3
    receipt = json.loads(audit.read_bytes())
    used = receipt['axioms']
    need(isinstance(used, list) and set(used) <= ALLOWED, 'invalid stored axioms')
    need(receipt == dict(fingerprint(folder, pins()), axioms=used), f'{name}: stale proof audit')
    if action == 'replay':
        need(compile_claim(folder, True) == used, 'axiom set differs on replay')
    return 5


def maturity(record: Record) -> None:
    level = record.get('maturity')
    if type(level) is not int or not 0 <= level <= 6:
        raise ValueError('invalid proof maturity')
    required = []
    if level in (1, 2, 5, 6):
        required += ['statement', 'assumptions']
    if level in (2, 5, 6):
        required += ['argument', 'independent_check']
    if level >= 3:
        need(check(record.get('formal_claim', '')) >= (5 if level >= 5 else 3),
             'no verified target proof')
    if level == 4:
        lemmas = record.get('verified_lemmas')
        need(isinstance(lemmas, list) and lemmas and all(
            name != record['formal_claim'] and check(name) == 5 for name in lemmas), 'missing lemma audits')
        required.append('open_obligations')
    if level == 6:
        required += ['manuscript_match', 'novelty_review', 'significance', 'human_review']
    for field in required:
        need(isinstance(record.get(field), str) and record[field].strip(), f'missing {field}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['index', 'freeze', 'verify', 'replay'])
    parser.add_argument('name', nargs='?')
    args = parser.parse_args()
    try:
        if args.action != 'index':
            check_environment()
        need(args.name or args.action in ('index', 'replay'), 'specify a claim name')
        names = [args.name] if args.name else sorted(p.name for p in LIBRARY.iterdir() if p.is_dir())
        need(names, 'no proof records')
        for name in names:
            level = check(name, args.action)
            print(f'{name}: level {level} ({args.action})')
    except (OSError, KeyError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f'Proof gate blocked: {error}\n')
