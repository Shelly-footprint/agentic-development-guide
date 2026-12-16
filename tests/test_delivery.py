"""Offline regression tests. No real model, account or project required."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / 'skills/agent-delivery/scripts'


class DeliveryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.src = self.folder / 'source'
        self.src.mkdir()
        (self.src / '原版').write_text('one')
        (self.src / '副本').write_text('one')
        (self.src / 'private').write_text('stay local')
        self.task = self.folder / 'task'
        self.task.write_text('only edit the copy')
        self.runner = self.folder / 'mock'
        self.command = [sys.executable, '-B', str(TOOLS / 'dispatch.py'), '--root',
                        str(self.src), '--task', str(self.task), '--read', '原版', '--write', '副本']

    def invoke(self, *args, success=True):
        env = dict(os.environ, TMPDIR=str(self.folder), TEST_SECRET='must-not-pass')
        res = subprocess.run(self.command + list(args), env=env, text=True,
                             capture_output=True, timeout=12)
        self.assertEqual(res.returncode == 0, success, res.stderr)
        self.assertEqual((self.src / '副本').read_text(), 'one')
        self.assertEqual((self.src / '原版').read_text(), 'one')
        if res.stdout.strip():
            return json.loads(Path(res.stdout.strip()).read_text())

    def launch(self, body, success=True):
        self.runner.write_text("#!/bin/sh\nset -eu\ntest -z \"${TEST_SECRET:-}\"\ntest ! -e private\n"
                               "test -f TASK.md\necho simulated\n" + body)
        self.runner.chmod(0o700)
        return self.invoke('--execute', '--dsh', str(self.runner), '--timeout', '2', success=success)

    def test_preview(self):
        report = self.invoke()
        self.assertEqual(report['status'], 'prepared')
        self.assertEqual(set(report['before']), {'原版', '副本', 'TASK.md'})

    def test_success_still_needs_review(self):
        report = self.launch('echo two > 副本')
        self.assertEqual(report['status'], 'needs_independent_review')
        self.assertEqual(report['changes'], ['副本'])
        (Path(report['candidate'])/'副本').write_text('late')
        self.assertEqual((Path(report['review'])/'副本').read_text(), 'two\n')

    def test_late_background_write_is_blocked(self):
        report = self.launch('echo two > 副本; (sleep 2; echo bad > 原版) &', False)
        self.assertTrue(report['background_process'])
        self.assertNotIn('review', report)

    def test_reject_scope_change(self):
        for body in ['echo two > 原版','echo three > other','echo four > TASK.md','exit 1', 'true', 'chmod +x 原版; echo two > 副本']:
            with self.subTest(body=body):
                self.assertEqual(self.launch(body, False)['status'], 'blocked')

    def test_invalid_inputs(self):
        (self.src / 'alias').symlink_to(self.src / 'private')
        for path in ['alias', '../task', '.env', '原版', '/etc/hosts']:
            self.invoke('--write', path, success=False)

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_usage(self):
        sample = self.folder / 'session.jsonl'
        usage = dict(inputTokens=7, cacheReadTokens=13, outputTokens=5,
                     cacheWriteTokens=0, totalTokens=25)
        sample.write_text('\n'.join(json.dumps(dict(type=t, seq=i, data=dict(usage=usage)))
                                    for i,t in enumerate(['stream','assistant/message'])))
        cmd = ['node', str(TOOLS/'usage.cjs'), str(sample)]
        report = json.loads(subprocess.check_output(cmd))
        self.assertEqual(report['totalTokens'], 25)
        self.assertIsNone(report['actualCharge'])
        self.assertNotEqual(subprocess.run(cmd + [str(sample)],capture_output=True).returncode,0)

    @unittest.skipUnless(shutil.which('node'), 'requires Node')
    def test_previous_snapshot_of_same_session_is_not_another_run(self):
        a, b = self.folder/'one.jsonl', self.folder/'two.jsonl'
        header = json.dumps(dict(type='session', id='demo'))
        def row(seq):
            usage = dict(inputTokens=1, cacheReadTokens=0, cacheWriteTokens=0,
                         outputTokens=1, totalTokens=2)
            return json.dumps(dict(type='assistant/message', seq=seq, data=dict(usage=usage)))
        a.write_text('\n'.join([header, row(1)]))
        b.write_text('\n'.join([header, row(1), row(2)]))
        cmd = ['node', str(TOOLS/'usage.cjs'), str(a), str(b)]
        res = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn('重复会话', res.stderr)
