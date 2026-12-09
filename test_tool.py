"""Black-box CLI acceptance checks; run only in the specified container."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = str(Path(__file__).with_name("tool.py"))


def invoke(document, *path):
    return subprocess.run([sys.executable, SCRIPT, *path], input=document,
                          text=True, capture_output=True, timeout=5)


class QueryTests(unittest.TestCase):
    def success(self, document, path, expected):
        result = invoke(document, *path)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(json.loads(result.stdout), expected)

    def failure(self, document, path):
        result = invoke(document, *path)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("error:", result.stderr)

    def test_empty_path(self):
        self.success('{"a":[1,true,null]}', [], {"a": [1, True, None]})

    def test_numeric_keys_and_nesting(self):
        self.success('{"0":{"01":[{"2":"yes"}]}}', ["0", "01", "0", "2"], "yes")

    def test_separator_empty_and_dash_keys(self):
        self.success('{"a/b":{"":{"--help":7}}}', ["a/b", "", "--help"], 7)

    def test_array_and_zero_padded_index(self):
        self.success('[10,20]', ["01"], 20)

    def test_invalid_json(self):
        for document in ('{', 'NaN', '1 2', ''):
            with self.subTest(document=document):
                self.failure(document, [])

    def test_missing_key(self):
        self.failure('{"01":1}', ["1"])

    def test_bad_indices(self):
        for index in ("-1", "+1", "1.0", "", "x", "2", "9999999999999999999999999"):
            with self.subTest(index=index):
                self.failure('[0,1]', [index])

    def test_scalar_traversal(self):
        for document in ('null', 'true', '1', '"text"'):
            with self.subTest(document=document):
                self.failure(document, ["x"])


if __name__ == "__main__":
    unittest.main()
