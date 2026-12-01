import tempfile
import unittest
from pathlib import Path
from check_public import anchors, check_link, LEAK

class PublicChecks(unittest.TestCase):
    def test_heading_slugs_and_duplicates(self):
        self.assertEqual(anchors('# Hello, world!\n## Hello, world!\n```\n# Hidden\n```\n## Source confidence'), {'hello-world', 'hello-world-1', 'source-confidence'})

    def test_local_paths_and_fragments(self):
        # tempfile honors TMPDIR when set by the build environment.
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            page = root / 'README.md'
            page.write_text('# Start\n')
            other = root / 'guide.md'
            other.write_text('## Build & test\n')
            check_link(page, 'guide.md#build--test', root)
            check_link(page, '#start', root)
            check_link(page, 'https://example.org/no-fetch', root)
            for target in ('missing.md', 'guide.md#wrong', '../outside.md'):
                with self.subTest(target=target), self.assertRaises(ValueError):
                    check_link(page, target, root)

    def test_bounded_leak_patterns(self):
        self.assertIsNotNone(LEAK.search('password="not-a-real-password"'))
        self.assertIsNotNone(LEAK.search('/opt/data/private'))
        self.assertIsNone(LEAK.search('No SSID or cloud token is required.'))

if __name__ == '__main__':
    unittest.main()
