"""Exercise the shipped example without network or account access."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

folder = Path(__file__).resolve().parents[1] / 'skills/portable-to-agent-task'
spec = importlib.util.spec_from_file_location('gate', folder / 'scripts/check.py')
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


class Gate(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((folder/'format.md').read_text().split('```json')[1].split('```')[0])
        self.t = self.data['tasks'][0]
        self.sign()

    def sign(self):
        self.data['approval'] = {t['key']: gate.digest(t) for t in self.data['tasks']}

    def statuses(self):
        return [r['status'] for r in gate.inspect(self.data)]

    def test_preview(self):
        self.assertEqual(self.statuses(), ['review'])
        self.assertIn('task-key: find-text', gate.inspect(self.data)[0]['body'])
        self.data['approval'] = {}
        self.assertEqual(self.statuses(), ['hold'])

    def test_stale(self):
        for key in ['head', 'repo']:
            d = copy.deepcopy(self.data)
            d[key] = 'b'*40 if key == 'head' else 'other/reading'
            self.assertEqual(gate.inspect(d)[0]['status'], 'hold')
        self.t['body'] += ' and share'
        self.assertEqual(self.statuses(), ['hold'])

    def test_deps(self):
        self.t['depends'] = ['A']
        self.sign()
        self.data['verified']['A'] = 'closed'
        self.assertEqual(self.statuses(), ['hold'])
        self.data['verified']['A'] = dict(head=self.data['head'],repo=self.data['repo'],evidence='tested')
        self.assertEqual(self.statuses(), ['review'])

    def test_retry(self):
        self.data['tasks'].append(dict(self.t,key='next',title='Next',goal='another',paths=['b.txt']))
        self.sign()
        self.assertEqual(self.statuses(), ['review','hold'])
        self.data['existing'] = {'find-text': 1, 'next': None}
        self.t['title'] = 'renamed'
        self.sign()
        self.assertEqual(self.statuses(), ['hold','review'])

    def test_conflicts(self):
        for fields in [dict(key='copy'), dict(key='other',goal='different'), dict(paths=['x'])]:
            self.data['tasks'] = [self.t,dict(self.t,**fields)]
            self.data['existing'][self.data['tasks'][1]['key']] = None
            self.sign()
            self.assertEqual(self.statuses(), ['hold','hold'])

    def test_invalid_scope(self):
        for field in [dict(kind='parent'),dict(paths=[]),dict(paths=['.GIT/config']),dict(paths=['../x']),dict(paths=['/tmp/a']),dict(acceptance='')]:
            self.data['tasks'] = [dict(self.t,**field)]
            self.sign()
            self.assertEqual(self.statuses(), ['hold'])

    def test_overwritten_receipt(self):
        with self.assertRaises(ValueError):
            json.loads('{"existing":{"a":42,"a":null}}',object_pairs_hook=gate.unique)

    def test_second_marker(self):
        self.t['body'] += '<!-- task-key: other -->'
        self.sign()
        with self.assertRaises(ValueError):
            gate.inspect(self.data)

    def test_collisions(self):
        self.data['existing']['other'] = None
        alt = dict(self.t,key='other',goal='other',paths=['b.js'])
        self.data['tasks'].append(alt)
        self.sign()
        self.assertEqual(self.statuses(), ['hold','hold'])
        alt.update(title='other',paths=['src/SEARCH.js'])
        self.sign()
        self.assertEqual(self.statuses(), ['hold','hold'])
        alt.update(paths=['b.js'],depends=['find-text'])
        self.t['depends'] = ['other']
        self.data['verified'] = {k:dict(repo=self.data['repo'],head=self.data['head'],evidence='ok')
                                 for k in ('other','find-text')}
        self.sign()
        self.assertEqual(self.statuses(), ['hold','hold'])
