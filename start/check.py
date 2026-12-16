"""Read local setup clues. --practice NEW_DIR creates only an isolated exercise."""
import argparse
from pathlib import Path
import os
import re
import shutil

SKILLS = ('product-evolution', 'portable-to-agent-task', 'project-start', 'journey-review', 'issue-context-pack', 'product-acceptance', 'agent-delivery')


def text(path):
    try:
        if path.is_file() and not path.is_symlink() and path.stat().st_size < 500000:
            return path.read_text(encoding='utf-8', errors='replace')
    except OSError:
        pass
    return ''


def inspect(project, details=False):
    home = Path.home()
    codex = Path(os.getenv('CODEX_HOME') or home / '.codex')
    print('只读检查。不会联网、上传资料、修改设置或验证登录。')
    print('Git 命令', '找到' if shutil.which('git') else '未找到，可先做本地练习')
    parents = [project]
    for parent in project.parents:
        if (parents[-1] / '.git').exists():
            break
        parents.append(parent)
    if not (parents[-1] / '.git').exists():
        parents = [project]
        print('没有找到 Git 工作目录。不要把这里当成已同步的仓库。')
    else:
        print('找到 Git 目录。还要核对远端、分支和写入授权。')
    roots = [codex / 'skills', home / '.agents/skills']
    roots.extend(p / '.agents/skills' for p in parents)
    discovered = 0
    for name in SKILLS:
        files = {p.resolve() for root in roots for p in [root/name/'SKILL.md'] if p.is_file()}
        if files:
            discovered += 1
        state = '未在常用目录发现，按需核对客户端清单'
        warn = len(files) > 1
        if warn:
            state = '同名多份，先核对加载来源'
        elif files:
            entry = next(iter(files))
            body = text(entry)
            state = '发现文件，需新会话试用'
            if not re.search(r'(?m)^name:\s*' + re.escape(name) + r'\s*$', body):
                warn = True
                state = '核对文件名、格式或读取权限'
            bundled = Path(__file__).resolve().parent.parent/'skills'/name
            if (bundled/'SKILL.md').is_file():
                parts = [f.relative_to(bundled) for f in bundled.rglob('*')
                         if f.is_file() and f.suffix in {'.md', '.svg', '.yaml', '.py', '.cjs'}]
                if any(not text(entry.parent/f) or text(bundled/f) != text(entry.parent/f) for f in parts):
                    warn = True
                    state += '。和手册副本有差异，保留原件，先比较'
        if details or warn:
            print(name, state)
    if not details:
        if discovered:
            print(f'找到 {discovered} 种可选技能的文件，未验证能否调用。做练习无需安装。')
        else:
            print('可以直接做本地练习，无需安装额外技能。')
    clues = []
    for folder in [codex] + list(reversed(parents)):
        for name in ('AGENTS.override.md', 'AGENTS.md'):
            if text(folder/name).strip():
                if details:
                    print('发现规则入口', '个人' if folder == codex else '项目', name)
                if folder != codex:
                    clues.append(text(folder/name))
                break
    for folder in parents:
        for rel in ('CLAUDE.md', 'README.md', 'PROJECT_HANDOFF.md', 'docs/agents/issue-tracker.md'):
            clues.append(text(folder/rel))
    owners = {}
    for body in clues:
        for owner, repo in re.findall(r'github\.com/([\w.-]+)/([\w.-]+)', body):
            owners.setdefault(re.sub(r'\.git$', '', repo.lower()), set()).add(owner.lower())
    if any(len(s) > 1 for s in owners.values()):
        print('同名仓库出现不同所有者。可能含历史引用。投递前用完整链接核对。')
    if not details:
        print('下一步把你想做的事告诉 AI，让它先给你一个能试的结果。')
        return
    for label, rel in [('待办位置', 'issue-tracker'), ('反馈标签', 'triage-labels'), ('术语和决定', 'domain')]:
        found = any(text(folder/('docs/agents/' + rel + '.md')).strip() for folder in parents)
        print(label, '有常见说明文件，需核实内容' if found else '未发现常见文件，检查项目是否另有约定')
    print('下一步请让 AI 根据项目目标核对缺项。要用 Matt 工程技能时，把三项项目约定交给 AI 逐项复核。')


def practice(out):
    sample = Path(__file__).resolve().with_name('exercise.html')
    if not sample.is_file():
        raise SystemExit('请保留 start 整个文件夹，缺少 exercise.html。')
    if out.exists() or out.is_symlink():
        raise SystemExit('目录已存在，未覆盖。请选择一个新的练习目录。')
    if not out.parent.is_dir():
        raise SystemExit('请在已有目录下选择一个新的练习目录。')
    out.mkdir(mode=0o700)
    out = out.resolve()
    shutil.copyfile(sample, out/'before.html')
    shutil.copyfile(sample, out/'work.html')
    (out/'task.md').write_text(
        '# 本地练习 · 找回收藏\n\n'
        '只修改 work.html，保留 before.html。先复现再改。禁止联网或发布。\n\n'
        '1. 修改前两份网页都搜不到「海边」，都能搜到「厨房」。不符就先查版本。\n'
        '2. 让副本同时搜索标题和正文。\n'
        '3. 在副本逐项核对标题和结果数。\n\n'
        '- 「海边」只找到《周末散步》。\n'
        '- 「厨房」只找到《厨房笔记》。\n'
        '- 「火星」没有结果，页面提示换词。\n'
        '- 点清空后重新显示全部三篇。\n'
        '- 换一篇抽查。「薄荷」只找到《窗台上的春天》。\n\n'
        '只验搜索列表。按日期查找和打开原文未测。交回两份网页及各项实际结果。'
        '没法操作就写未测。\n', encoding='utf-8')
    print('练习已创建。两份网页现在相同，下一步请 AI 按任务说明修副本。')
    print('任务说明（先看任务）', (out/'task.md').as_uri())
    print('原版（只对照，不要修改）', (out/'before.html').as_uri())
    print('修改副本（只改这个文件）', (out/'work.html').as_uri())
    print('请先看 task.md，再打开 before.html 复现，只修改 work.html，保留 before.html。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--project', type=Path, default=Path.cwd())
    parser.add_argument('--practice', type=Path, metavar='NEW_DIR')
    parser.add_argument('--details', action='store_true', help='逐项列出技能和项目配置的检查结果')
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error('目标项目目录不存在。')
    if not args.practice or args.details:
        inspect(args.project.resolve(), details=args.details)
    if args.practice:
        practice(args.practice)
