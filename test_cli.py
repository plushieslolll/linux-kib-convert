import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-kib-convert.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        self.check(['1', 'kB', 'B'], '', '1000.000000 B')
        self.check(['1', 'KiB', 'kB'], '', '1.024000 kB')

    def test_input_boundaries(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, *['oops', 'B']], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        self.check(['1.5', 'MiB', 'KiB'], '', '1536.000000 KiB')

    def test_json_lines(self):
        args = ['--jsonl', '1536', 'B', 'KiB']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'value': '1.5', 'unit': 'KiB'}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['1024', 'B', 'KiB'], '', '1.000000 KiB')
        self.check(['1', 'TB', 'GB'], '', '1000.000000 GB')
        self.check(['-1', 'B'], '', None)

if __name__ == '__main__':
    unittest.main()
