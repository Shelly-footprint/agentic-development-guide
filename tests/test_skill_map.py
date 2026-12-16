"""Keep the skill names in the visible diagram, not just the nearby table."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'tools' / 'chain.md'


class SkillMap(unittest.TestCase):
    def test_can_reach_map_from_home(self):
        home = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('](tools/chain.md)', home)
        self.assertIn('](tools/chain.md#只验收不改代码)', home)
        self.assertIn('## 只验收，不改代码', PAGE.read_text(encoding='utf-8'))

    def test_diagram_names_the_skills_in_the_guide(self):
        page = PAGE.read_text(encoding='utf-8')
        self.assertRegex(page, r'!\[[^\]]+\]\(skill-flow\.svg\)')
        svg = ET.parse(PAGE.with_name('skill-flow.svg'))
        labels = [''.join(t.itertext()) for t in svg.iter('{http://www.w3.org/2000/svg}text')]
        names = set(re.findall(r'\]\(\.\./skills/([^/]+)/', page))
        for name in names:
            self.assertTrue((ROOT / 'skills' / name / 'SKILL.md').is_file(), name)
        self.assertTrue({'project-start', 'journey-review', 'product-evolution',
                         'portable-to-agent-task', 'issue-context-pack',
                         'agent-delivery', 'product-acceptance'} <= names)
        for name in names:
            with self.subTest(name=name):
                self.assertTrue(any(name in line for line in labels), name)


if __name__ == '__main__':
    unittest.main()
