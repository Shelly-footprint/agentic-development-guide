"""Stage a minimal copy. Run one DSH pass only when explicitly requested."""
import argparse
import hashlib
import json
from pathlib import Path
import os
import signal
import subprocess
import tempfile
import time


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()


def inventory(root):
    result = {}
    for f in root.rglob('*'):
        name = f.relative_to(root).as_posix()
        require(not f.is_symlink(), '拒绝符号链接 ' + name)
        if f.is_dir():
            continue
        require(f.is_file() and f.stat().st_nlink == 1, '拒绝特殊文件或硬链接 ' + name)
        result[name] = digest(f)
    return result


def stop_remaining(group):
    try:
        os.killpg(group, signal.SIGKILL)
    except ProcessLookupError:
        return False
    return True


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--task', type=Path, required=True)
    p.add_argument('--read', action='append', default=[])
    p.add_argument('--write', action='append', required=True)
    p.add_argument('--execute', action='store_true')
    p.add_argument('--dsh', type=Path)
    p.add_argument('--patch', type=Path)
    p.add_argument('--timeout', type=int, default=300)
    a = p.parse_args()
    src = a.root.resolve(strict=True)
    require(src.is_dir() and a.task.is_file() and not a.task.is_symlink(), '需要源目录和已审核的交接包')
    require(a.timeout > 0, '超时必须大于零')
    require(not set(a.read) & set(a.write), '同一文件不能同时只读和可写')
    task = a.task.read_text(encoding='utf-8')
    require(task.strip(), '交接包为空')
    files = {}
    for name in a.read + a.write:
        rel = Path(name)
        require(not rel.is_absolute() and rel.parts and '..' not in rel.parts
                and name == rel.as_posix() and '\\' not in name, '只接受规范相对路径')
        for part in rel.parts:
            low = part.lower()
            require(not low.startswith(('.env', '.git', '.ssh', '.credentials'))
                    and low not in {'task.md', 'agents.md', '.codex', '.agents', 'id_rsa', 'id_ed25519'}
                    and not low.endswith(('.pem', '.key', '.p12')), '禁止复制敏感或控制文件')
        f = src / rel
        require(not any((src / parent).is_symlink() for parent in [rel, *rel.parents]),
                '源路径含符号链接')
        if f.exists():
            require(f.is_file() and f.resolve() != a.task.resolve(), '源应是普通文件')
            files[name] = f
        else:
            require(name in a.write, '缺少只读文件 ' + name)
    if a.execute:
        require(os.name == 'posix' and a.dsh and a.dsh.is_absolute()
                and a.dsh.is_file() and os.access(a.dsh, os.X_OK), '请提供已核对的 DSH 可执行绝对路径')
        require(not a.patch or (a.patch.is_absolute() and a.patch.is_file()), '临时配置路径无效')
    temp = Path(tempfile.gettempdir()).resolve()
    require(src != temp and src not in temp.parents, '临时目录必须在源目录外')
    run = Path(tempfile.mkdtemp(prefix='agent-delivery-'))
    work = run / 'candidate'
    work.mkdir(mode=0o700)
    for name, f in files.items():
        dest = work / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open('xb') as handle:
            handle.write(f.read_bytes())
    (work / 'TASK.md').write_text(task, encoding='utf-8')
    before = inventory(work)
    modes = {k: (work/k).stat().st_mode for k in before}
    meta = {'candidate': str(work), 'before': before, 'write': a.write, 'status': 'prepared'}
    record = run / 'result.json'

    def save():
        record.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')

    save()
    print(record, flush=True)
    if not a.execute:
        return
    cmd = [str(a.dsh), 'headless']
    if a.patch:
        cmd.extend(['--patch', str(a.patch)])
    cmd.extend(['--permission-mode', 'workspace-write', '--approval-policy', 'never',
                '只在当前隔离副本读 TASK.md，按其批准范围实现和自测。仅能改以下相对路径：'
                + json.dumps(a.write, ensure_ascii=False)
                + '。不读个人资料，不联网取材，不安装、不发布。返回证据和未测项。'])
    env = {k: os.environ[k] for k in ('PATH', 'LANG', 'LC_ALL', 'TMPDIR') if k in os.environ}
    home = run / 'home'
    home.mkdir(mode=0o700)
    env.update(HOME=str(home), DSH_HOME=str(run / 'profile'), DSH_TELEMETRY_MODE='DISABLED')
    start = time.monotonic()
    meta['status'] = 'running'
    save()
    with (run / 'reply.txt').open('xb') as reply, (run / 'private.log').open('xb') as log:
        try:
            proc = subprocess.Popen(cmd, cwd=work, env=env, stdin=subprocess.DEVNULL,
                                    stdout=reply, stderr=log, start_new_session=True)
        except OSError:
            meta['status'] = 'launch_failed'
            save()
            raise
        try:
            code = proc.wait(timeout=a.timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            stop_remaining(proc.pid)
            proc.wait()
            meta['status'] = 'stopped'
            save()
            raise SystemExit('已停止，不能整合')
    leftover = stop_remaining(proc.pid)
    meta.update(background_process=leftover, seconds=round(time.monotonic()-start, 2), exit_code=code, status='needs_inspection')
    save()
    require(work.is_dir() and not work.is_symlink(), '候选目录异常')
    after = inventory(work)
    changes = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k)
                     or modes[k] != (work/k).stat().st_mode)
    extra = sorted(set(changes) - set(a.write))
    removed = sorted(before.keys() - after.keys())
    ok = (not leftover and code == 0 and changes and not extra and not removed
          and (run / 'reply.txt').stat().st_size > 0)
    if ok:
        # Use the captured bytes for review, never the worker's live tree.
        snapshot = run / 'review'
        snapshot.mkdir(mode=0o700)
        for name, expected in after.items():
            data = (work/name).read_bytes()
            require(hashlib.sha256(data).hexdigest() == expected, '交付物在检查后变化')
            dest = snapshot / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open('xb') as file:
                file.write(data)
        require(inventory(snapshot) == after and inventory(work) == after, '快照与检查结果不一致')
        meta['review'] = str(snapshot)
    meta.update(changes=changes, unexpected=extra, removed=removed, after=after,
                status='needs_independent_review' if ok else 'blocked')
    save()
    require(ok, '执行失败、越界或没有可验收结果。请检查本地回执，不要整合。')


if __name__ == '__main__':
    main()
