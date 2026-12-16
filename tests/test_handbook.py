"""Offline structure checks. Human-readable meaning still needs a cold read."""
from pathlib import Path
import re
import unittest
from unicodedata import east_asian_width
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^)]+)\)')
FENCE = re.compile(r'^```[^\n]*\n(.*?)^```[ \t]*$', re.M | re.S)


def documents():
    return {p.resolve(): p.read_text(encoding='utf-8')
            for p in ROOT.rglob('*.md')
            if not any(a.startswith('.') for a in p.relative_to(ROOT).parts)}


def anchors(body):
    # Only the heading styles used here. Check exact GitHub rendering separately.
    for title in re.findall(r'^#+ (.*)', FENCE.sub('', body), re.M):
        yield re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')


class Handbook(unittest.TestCase):
    def test_reader_can_reach_every_page_and_follow_local_links(self):
        pages = documents()
        visited = set()
        pending = [ROOT / 'README.md']
        while pending:
            current = pending.pop()
            if current in visited:
                continue
            visited.add(current)
            for _, _, href in LINK.findall(FENCE.sub('', pages[current])):
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                path = (current.parent / unquote(url.path)).resolve() if url.path else current
                with self.subTest(page=current.name, href=href):
                    self.assertIn(ROOT, path.parents)
                    self.assertTrue(path.is_file())
                    if path in pages:
                        if url.fragment:
                            self.assertIn(unquote(url.fragment), set(anchors(pages[path])))
                        pending.append(path)
        self.assertEqual(set(pages), visited)

    def test_home_explains_the_guide_and_routes_readers(self):
        home = (ROOT / 'README.md').read_text(encoding='utf-8')
        visible = re.sub(r'<details>.*?</details>', '', home, flags=re.S)
        intro = visible.split('\n## ', 1)[0]
        self.assertIn('Agentic Development Guide', intro)
        self.assertIn('产品', intro)
        routes = {href for _, _, href in LINK.findall(visible)}
        self.assertIn('practices/README.md#加一个功能会动到哪里', routes)
        self.assertIn('practices/README.md', routes)
        pages = {urlsplit(href).path for href in routes}
        for page in ('start/README.md', 'practices/README.md', 'tools/README.md',
                     'collaboration/working-agreement.md', 'notes/README.md'):
            self.assertIn(page, pages)
        for detail in ('Download ZIP', 'exercise.html', 'before.html', 'work.html'):
            self.assertNotIn(detail, home)

    def test_home_shows_both_diagrams_without_expanding_details(self):
        home = (ROOT / 'README.md').read_text(encoding='utf-8')
        visible = re.sub(r'<details>.*?</details>', '', home, flags=re.S)
        figures = FENCE.findall(visible)
        for labels in (('真实开发实践', '验证', '最佳实践', '工具', '下一次', '↺'),
                       ('README', '快速开始', '开发最佳实践', '工具', '人机协作', '实践笔记')):
            with self.subTest(labels=labels):
                self.assertTrue(any(all(label in fig for label in labels)
                                    for fig in figures))

    def test_first_visit_needs_only_the_exercise_text(self):
        lesson = (ROOT / 'start/README.md').read_text(encoding='utf-8')
        self.assertIn('快速开始', lesson.splitlines()[0])
        self.assertIn('Download ZIP', lesson)
        self.assertIn('exercise.html', lesson)
        self.assertLess(lesson.index('```text'), lesson.index('Download ZIP'))
        prompt = FENCE.search(lesson).group(1)
        for sample in ('周末散步', '厨房笔记', '窗台上的春天', '海边', '薄荷', '火星',
                       '清空', 'before.html', 'work.html', '未测'):
            self.assertIn(sample, prompt)
        self.assertNotRegex(prompt, '请先下载|请先安装|下方清单|附上仓库')
        after = lesson.split('## 开始自己的项目')[1]
        self.assertEqual(len(FENCE.findall(after)), 1)
        self.assertFalse(LINK.findall(after))
        self.assertNotRegex(after, r'--project|Matt|setup|派工|技能')

    def test_inline_figures_survive_edits(self):
        embedded = set()
        for page, body in documents().items():
            for image, alt, href in LINK.findall(FENCE.sub('', body)):
                if not image:
                    continue
                with self.subTest(page=page.name, figure=href):
                    self.assertTrue(alt.strip())
                    if href.endswith('.svg') and not urlsplit(href).scheme:
                        figure = (page.parent / href).resolve()
                        embedded.add(figure)
                        root = ET.parse(figure).getroot()
                        self.assertTrue(root.findtext('{*}title'))
                        self.assertTrue(any(t.text for t in root.iter('{http://www.w3.org/2000/svg}text')))
        self.assertEqual(embedded, set(ROOT.rglob('*.svg')))
        # Catch removal of both a diagram and its reference.
        for topic in ('flow', 'roles', 'start', 'branch', 'change', 'paths',
                      'team', 'decisions', 'friday', 'skill-flow'):
            self.assertIn(topic, {p.stem for p in embedded})

    def test_copying_a_template_does_not_require_the_next_paragraph(self):
        body = (ROOT / 'templates.md').read_text(encoding='utf-8')
        cards = re.split(r'^## \d+\s+', body, flags=re.M)[1:]
        self.assertGreaterEqual(len(cards), 6)
        for card in cards:
            with self.subTest(card=card.splitlines()[0]):
                prompt = FENCE.search(card)
                self.assertIsNotNone(prompt)
                self.assertNotRegex(prompt.group(1), '下方清单|下面的清单|上述步骤|上一段')
                example = card[prompt.end():].split('<details>')[0]
                self.assertIn('虚构', example)
                self.assertTrue(example.strip())

    def test_text_examples_and_folds(self):
        for page, body in documents().items():
            with self.subTest(page=str(page.relative_to(ROOT))):
                self.assertEqual(body.count('<details>'), body.count('</details>'))
                self.assertEqual(body.count('<details>'), body.count('<summary>'))
                self.assertNotIn('```', FENCE.sub('', body))
                for block in re.findall(r'^```(?:text|sh)\n(.*?)^```', body, re.S | re.M):
                    for line in block.splitlines():
                        # Conservative estimate for narrow screens. Confirm in browser too.
                        width = sum(14 if east_asian_width(c) in ('W', 'F') else 8.5 for c in line)
                        self.assertLessEqual(width, 240, line)
