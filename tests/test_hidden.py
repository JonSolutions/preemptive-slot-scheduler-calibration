"""Replay sealed instances using the collected artifact, not the agent runtime."""
from __future__ import annotations
import json
import os
import pathlib
import signal
import subprocess
import tempfile
import shutil
import pytest
import checker

ROOT = pathlib.Path('/tests')
ENGINE = pathlib.Path('/app/dispatch/engine.py')
UID = GID = 10001
CASES = sorted((ROOT / 'cases').glob('*.json'))


def reject_duplicate_keys(pairs):
    data = {}
    for k, v in pairs:
        if k in data:
            raise ValueError('duplicate JSON key in candidate output')
        data[k] = v
    return data


def kill_candidates():
    for entry in pathlib.Path('/proc').iterdir():
        if not entry.name.isdigit():
            continue
        try:
            if entry.stat().st_uid == UID:
                os.kill(int(entry.name), signal.SIGKILL)
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            pass


def run_candidate(case, timeout=60):
    assert ENGINE.is_file(), 'the declared artifact is missing'
    os.chown(ENGINE, 0, 0)
    os.chmod(ENGINE, 0o555)
    wd = pathlib.Path(tempfile.mkdtemp(prefix='shift-', dir='/tmp'))
    os.chown(wd, UID, GID)
    os.chmod(wd, 0o700)
    try:
        inp, out = wd / 'input.json', wd / 'output.json'
        inp.write_text(json.dumps(case, sort_keys=True), encoding='utf-8')
        os.chown(inp, 0, 0)
        os.chmod(inp, 0o444)
        cmd = ['setpriv', '--no-new-privs', f'--reuid={UID}', f'--regid={GID}',
               '--clear-groups', 'python3', '-B', '-I', str(ENGINE), str(inp), str(out)]
        env = {'PATH':'/usr/local/bin:/usr/bin:/bin', 'HOME':'/nonexistent',
               'PYTHONNOUSERSITE':'1','PYTHONPATH':'','PYTHONDONTWRITEBYTECODE':'1',
               'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
        proc = subprocess.Popen(cmd, cwd=str(wd), env=env, stdin=subprocess.DEVNULL,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                start_new_session=True)
        try:
            proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            try: os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError: pass
            proc.wait()
            raise AssertionError(f'candidate exceeded {timeout} seconds')
        finally:
            try: os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError: pass
            kill_candidates()
        assert proc.returncode == 0, f'candidate exited {proc.returncode}'
        assert out.is_file(), 'candidate did not produce the requested JSON file'
        assert out.stat().st_size <= 200000, 'candidate output exceeds size limit'
        return json.loads(out.read_text(encoding='utf-8'), object_pairs_hook=reject_duplicate_keys,
                          parse_constant=lambda value: (_ for _ in ()).throw(ValueError('invalid JSON constant')))
    finally:
        shutil.rmtree(wd, ignore_errors=True)


@pytest.mark.parametrize('path', CASES, ids=lambda p:p.stem)
def test_hidden_case(path):
    case=json.loads(path.read_text(encoding='utf-8'))
    oracle=json.loads((ROOT / 'goldens' / path.name).read_text(encoding='utf-8'))
    result=run_candidate(case)
    violations=checker.check(case, result)
    assert not violations, violations
    assert result == oracle, 'feasible submitted schedule is not the canonical lexicographic optimum'
