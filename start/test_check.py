"""Tests for check.py practice output and safety. Standard library only."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

START = Path(__file__).resolve().parent
CHECK = START / 'check.py'
TEMPLATE = START / 'exercise.html'


LABELS = {'任务说明': 'task.md', '原版': 'before.html', '修改副本': 'work.html'}


def file_uri_path(uri):
    parts = urlsplit(uri)
    assert parts.scheme == 'file', uri
    return Path(unquote(parts.path))


def assert_labeled_uris(case, stdout):
    lines = [line for line in stdout.splitlines() if 'file://' in line]
    case.assertEqual(len(lines), 3, stdout)
    paired = {}
    for line in lines:
        labels = [label for label in LABELS if label in line]
        case.assertEqual(len(labels), 1, line)
        label = labels[0]
        uris = re.findall(r'file://[^\s]+', line)
        case.assertEqual(len(uris), 1, line)
        path = file_uri_path(uris[0])
        case.assertEqual(path.name, LABELS[label], line)
        case.assertNotIn(label, paired, line)
        paired[label] = path
    case.assertEqual(set(paired), set(LABELS), stdout)
    return paired


class CheckPracticeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.home = self.root / 'home'
        self.codex = self.root / 'codex'
        self.project = self.root / 'proj'
        for folder in (self.home, self.codex, self.project):
            folder.mkdir()

    def run_check(self, args, cwd=None, check=CHECK):
        env = os.environ.copy()
        env['HOME'] = str(self.home)
        env['CODEX_HOME'] = str(self.codex)
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        return subprocess.run(
            [sys.executable, '-B', str(check), *args],
            cwd=str(cwd or self.project), env=env,
            text=True, capture_output=True, check=False,
        )

    def test_default_check_is_read_only_and_prints_no_links(self):
        result = self.run_check(['--project', str(self.project)])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('只读检查', result.stdout)
        self.assertNotIn('file://', result.stdout + result.stderr)
        self.assertEqual(list(self.project.iterdir()), [])
        self.assertEqual(list(self.home.iterdir()), [])
        self.assertEqual(list(self.codex.iterdir()), [])

    def test_first_run_does_not_turn_optional_setup_into_a_to_do_list(self):
        for args in ([], ['--practice', 'scratch']):
            with self.subTest(args=args):
                run = self.run_check(args)
                self.assertEqual(run.returncode, 0, run.stderr)
                for word in ('未在常用目录发现', '未发现常见文件', 'Matt', 'project-start'):
                    self.assertNotIn(word, run.stdout)
                if args:
                    self.assertIn('练习已创建', run.stdout)
                    self.assertNotIn('只读检查', run.stdout)
                else:
                    self.assertIn('无需安装', run.stdout)

    def test_detailed_check_only_when_requested(self):
        run = self.run_check(['--details'])
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('project-start', run.stdout)
        self.assertIn('待办位置', run.stdout)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_project_start_does_not_claim_activation(self):
        folder = self.codex/'skills'/'project-start'
        folder.mkdir(parents=True)
        entry = folder/'SKILL.md'
        body = '---\nname: project-start\n---\nlocal version'
        entry.write_text(body, encoding='utf-8')
        result = self.run_check(['--project', str(self.project), '--details'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('project-start 发现文件，需新会话试用', result.stdout)
        self.assertIn('未验证能否调用', self.run_check([]).stdout)
        self.assertEqual(entry.read_text(encoding='utf-8'), body)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_non_matching_copy_stays_visible_in_summary(self):
        start = self.root/'book'/'start'
        start.mkdir(parents=True)
        script = start/'check.py'
        shutil.copyfile(CHECK, script)
        for root, version in ((self.codex, 'old'), (start.parent, 'current')):
            skill = root/'skills'/'project-start'
            skill.mkdir(parents=True)
            (skill/'SKILL.md').write_text('---\nname: project-start\n---\n' + version,
                                           encoding='utf-8')
        summary = self.run_check([], check=script)
        self.assertEqual(summary.returncode, 0, summary.stderr)
        self.assertIn('和手册副本有差异', summary.stdout)
        self.assertNotIn('未在常用目录发现', summary.stdout)

    def test_task_alone_covers_another_article_and_the_scope(self):
        result = self.run_check(['--practice', 'example'])
        self.assertEqual(result.returncode, 0, result.stderr)
        task = (self.project/'example'/'task.md').read_text(encoding='utf-8')
        for expected in ('海边', '厨房', '火星', '清空', '「薄荷」只找到《窗台上的春天》',
                         '只验搜索列表', '打开原文未测'):
            with self.subTest(expected=expected):
                self.assertIn(expected, task)

    def test_success_prints_three_real_file_uris_with_special_relative_path(self):
        name = '练习 目录 #1'
        result = self.run_check(
            ['--project', str(self.project), '--practice', name])
        self.assertEqual(result.returncode, 0, result.stderr)
        uris = re.findall(r'file://[^\s]+', result.stdout)
        self.assertEqual(len(uris), 3, result.stdout)
        self.assertEqual(len(set(uris)), 3)
        by_name = {}
        for uri in uris:
            self.assertTrue(uri.isascii(), uri)
            self.assertNotIn('#', uri, uri)
            self.assertIn('%23', uri)
            self.assertIn('%20', uri)
            path = file_uri_path(uri)
            self.assertTrue(path.is_file(), uri)
            self.assertEqual(path.parent, (self.project / name).resolve())
            by_name[path.name] = path
        self.assertEqual(set(by_name), {'before.html', 'work.html', 'task.md'})
        self.assertEqual(
            by_name['before.html'].read_bytes(), TEMPLATE.read_bytes())
        self.assertEqual(
            by_name['work.html'].read_bytes(), TEMPLATE.read_bytes())
        task = by_name['task.md'].read_text(encoding='utf-8')
        self.assertIn('只修改 work.html', task)
        self.assertIn('先复现再改', task)
        self.assertIn('先看 task.md', result.stdout)
        self.assertIn('只修改 work.html', result.stdout)
        self.assertIn('任务说明', result.stdout)
        self.assertIn('原版', result.stdout)
        self.assertIn('修改副本', result.stdout)
        paired = assert_labeled_uris(self, result.stdout)
        self.assertEqual(
            {LABELS[label]: path for label, path in paired.items()}, by_name)

    def test_absolute_special_path_uris_match_files(self):
        parent = self.root / '绝对 路径 #2'
        parent.mkdir()
        dest = parent / '练习 副本'
        result = self.run_check(
            ['--project', str(self.project), '--practice', str(dest)])
        self.assertEqual(result.returncode, 0, result.stderr)
        uris = re.findall(r'file://[^\s]+', result.stdout)
        self.assertEqual(len(uris), 3, result.stdout)
        found = {}
        for uri in uris:
            self.assertIn('%23', uri)
            self.assertIn('%20', uri)
            path = file_uri_path(uri)
            self.assertTrue(path.is_file(), uri)
            self.assertEqual(path.parent, dest.resolve())
            found[path.name] = path
        self.assertEqual(set(found), {'before.html', 'work.html', 'task.md'})
        paired = assert_labeled_uris(self, result.stdout)
        self.assertEqual(
            {LABELS[label]: path for label, path in paired.items()}, found)

    def test_second_run_does_not_overwrite_and_prints_no_links(self):
        dest = self.project / '练习 目录 #1'
        first = self.run_check(
            ['--project', str(self.project), '--practice', str(dest)])
        self.assertEqual(first.returncode, 0, first.stderr)
        marker = 'my own edit\n'
        (dest / 'work.html').write_text(marker, encoding='utf-8')
        before = (dest / 'before.html').read_bytes()
        task = (dest / 'task.md').read_bytes()
        second = self.run_check(
            ['--project', str(self.project), '--practice', str(dest)])
        self.assertNotEqual(second.returncode, 0)
        self.assertNotIn('file://', second.stdout + second.stderr)
        self.assertIn('未覆盖', second.stdout + second.stderr)
        self.assertEqual(
            (dest / 'work.html').read_text(encoding='utf-8'), marker)
        self.assertEqual((dest / 'before.html').read_bytes(), before)
        self.assertEqual((dest / 'task.md').read_bytes(), task)
        self.assertEqual(
            sorted(p.name for p in dest.iterdir()),
            ['before.html', 'task.md', 'work.html'])

    def test_missing_parent_fails_without_links_or_creation(self):
        dest = self.root / '不存在' / '练习'
        result = self.run_check(
            ['--project', str(self.project), '--practice', str(dest)])
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn('file://', result.stdout + result.stderr)
        self.assertFalse((self.root / '不存在').exists())

    def test_missing_template_fails_without_links(self):
        copy_start = self.root / 'copy' / 'start'
        copy_start.mkdir(parents=True)
        copied = copy_start / 'check.py'
        shutil.copyfile(CHECK, copied)
        dest = self.project / '练习'
        result = self.run_check(
            ['--project', str(self.project), '--practice', str(dest)],
            check=copied)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn('file://', result.stdout + result.stderr)
        self.assertFalse(dest.exists())


if __name__ == '__main__':
    unittest.main()
