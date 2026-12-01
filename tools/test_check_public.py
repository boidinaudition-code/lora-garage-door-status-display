# SPDX-License-Identifier: MIT
import hashlib
import json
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

    def test_builder_navigation_and_download_instructions(self):
        root = Path(__file__).resolve().parents[1]
        readme = (root / 'README.md').read_text()
        for destination in ('docs/hardware.md', 'docs/printing.md#files-and-downloads',
                            'docs/printing.md#generate-from-a-clean-checkout',
                            'docs/assembly.md', 'docs/wiring.md', 'docs/firmware.md',
                            'docs/operation.md#troubleshooting'):
            with self.subTest(destination=destination):
                self.assertIn(f']({destination})', readme)
                check_link(root / 'README.md', destination, root)
        printing = (root / 'docs/printing.md').read_text()
        workflow = (root / '.github/workflows/cad-validation.yml').read_text()
        self.assertIn('/actions/workflows/cad-validation.yml', printing)
        self.assertIn('](#generate-from-a-clean-checkout)', printing)
        self.assertIn('Sign in to GitHub', printing)
        self.assertIn('30 days', printing)
        self.assertIn('retention-days: 30', workflow)
        self.assertIn('`garage-state-clone-cad-step-stl`', printing)
        self.assertIn('name: garage-state-clone-cad-step-stl', workflow)
        self.assertIn('branches: [main]', workflow)

    def test_project_licenses_and_vendor_exclusions(self):
        root = Path(__file__).resolve().parents[1]
        mit = (root / 'LICENSE').read_text()
        self.assertTrue(mit.startswith('MIT License\n\nCopyright (c) 2026 Romain Boidin\n'))
        self.assertIn('Permission is hereby granted, free of charge', mit)
        self.assertIn('THE SOFTWARE IS PROVIDED "AS IS"', mit)
        # Pin the complete, unmodified legalcode downloaded from Creative Commons.
        cc = (root / 'LICENSE-CC-BY-SA-4.0').read_bytes()
        self.assertEqual(hashlib.sha256(cc).hexdigest(),
                         '28a9529c7d0bb4dc51f4bf5c116a3d16ef247a052f7591466768ddf563fd1cf5')
        manifest = json.loads((root / 'cad/vendor_models/manifest.json').read_text())
        paths = {f'cad/refs/{key}.brep.z.b64' for key in ('servo', 'xiao', 'wio', 'transistor')}
        self.assertEqual({c['git_geometry_path'] for c in manifest['components']}, paths)
        exclusion = manifest['licensing']['third_party_models']
        self.assertIn('excluded from both MIT and CC BY-SA 4.0', exclusion)
        self.assertIn('redistribution rights are undocumented', exclusion)
        for document in ('NOTICE.md', 'docs/rights.md'):
            text = (root / document).read_text()
            self.assertIn('excluded from both mit and cc by-sa 4.0', text.lower())
            for path in paths:
                self.assertIn(path, text)
        rights = (root / 'docs/rights.md').read_text()
        self.assertIn('CAD Python is an explicit exception', rights)
        self.assertIn('LoRa Garage Door Status Display by Romain Boidin', rights)

if __name__ == '__main__':
    unittest.main()
