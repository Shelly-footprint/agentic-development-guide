"""Local preview only. No network, command execution, or ticket writes."""
import hashlib
import json
import re
import sys
from pathlib import Path


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError()
    return obj


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def strings(value):
    return isinstance(value, list) and all(nonempty(x) for x in value)


def safe_path(p):
    return (not re.search(r'[\\:*?\[\]\x00-\x1f]', p)
            and all(x.casefold() not in ('', '.', '..', '.git') for x in p.split('/')))


def digest(task):
    raw = json.dumps(task, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(raw.encode()).hexdigest()


def inspect(data):
    repo, head, tasks = data['repo'], data['head'], data['tasks']
    if 'task-key:' in json.dumps(tasks, ensure_ascii=False).casefold():
        raise ValueError()
    if not (re.fullmatch(r'[\w.-]+/[\w.-]+', repo) and re.fullmatch('[a-f0-9]{40}', head)
            and isinstance(tasks, list) and tasks and all(isinstance(t, dict) for t in tasks)):
        raise ValueError()
    known, receipts = data.get('existing'), data.get('approval', {})
    verified = data.get('verified', {})
    if not all(isinstance(m, dict) for m in [receipts, verified]):
        raise ValueError()
    seen = {}
    for t in tasks:
        for field in ('key', 'goal', 'title'):
            value = str(t.get(field, '')).strip().casefold()
            seen[field, value] = seen.get((field, value), 0) + 1
    batch = [t.get('key') for t in tasks]
    results = []
    for t in tasks:
        key = t.get('key', '')
        if not isinstance(key, str) or not re.fullmatch('[a-z0-9][a-z0-9-]{0,63}', key):
            raise ValueError()
        why = []
        if any(seen[f, str(t.get(f, '')).strip().casefold()] > 1 for f in ('key', 'goal', 'title')):
            why.append('批内重复')
        if t.get('repo') != repo or t.get('base') != head:
            why.append('项目或版本变化')
        if t.get('kind') != 'leaf' or not all(nonempty(t.get(f)) for f in
                ('title', 'goal', 'body', 'exclude', 'acceptance', 'recovery', 'checks')):
            why.append('父单或内容不全')
        paths = t.get('paths')
        if not strings(paths) or not paths or not all(map(safe_path, paths)):
            why.append('文件范围不清')
        elif any(set(map(str.casefold, paths)).intersection(map(str.casefold, o['paths'])) for o in tasks
                 if o is not t and strings(o.get('paths'))):
            why.append('编辑范围重叠')
        deps = t.get('depends')
        if not strings(deps) or any(d in batch for d in deps) or any(
                not isinstance(verified.get(d), dict) or verified[d].get('head') != head
                or verified[d].get('repo') != repo or not nonempty(verified[d].get('evidence'))
                for d in deps):
            why.append('交付依赖未证实')
        if not isinstance(known, dict) or key not in known:
            why.append('尚未查重')
        elif known[key] is not None:
            why.append('回查原单或回执')
        signature = digest(t)
        if receipts.get(key) != signature:
            why.append('缺少匹配的确认版本')
        marker = '<!-- task-key: ' + key + ' -->'
        preview = '\n\n'.join([marker] + [name + '\n' + str(t.get(f, '')) for name, f in (
            ('目标', 'goal'), ('背景', 'body'), ('版本', 'base'), ('允许文件', 'paths'),
            ('不做', 'exclude'), ('依赖', 'depends'), ('验收', 'acceptance'),
            ('失败恢复', 'recovery'), ('验证', 'checks'))])
        results.append(dict(key=key, fingerprint=signature, reasons=why,
                            status='hold' if why else 'review', title=t.get('title'), body=preview))
    return results


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError()
        rows = inspect(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'), object_pairs_hook=unique))
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        sys.exit('无法核对输入，停止该批次。请检查文件及字段。')
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    sys.exit(2 if any(r['reasons'] for r in rows) else 0)
