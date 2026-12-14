import unittest

from qstring import build_query, empty_keys, filled_keys, first_value, has_key, key_count, key_names, last_value, parse_query, repeated_keys, unique_keys, value_count, without_key, unique_count, repeat_count, all_unique


class QstringTest(unittest.TestCase):
    def test_repeated_keys(self) -> None:
        got = parse_query("?tag=a&tag=b&q=")
        self.assertEqual(got, {"tag": ["a", "b"], "q": [""]})
        self.assertEqual(parse_query(build_query(got)), got)
        self.assertEqual(first_value(got, "tag"), "a")
        self.assertEqual(first_value(got, "missing", "no"), "no")
        self.assertEqual(without_key(got, "tag"), {"q": [""]})
        self.assertEqual(value_count(got, "tag"), 2)
        self.assertEqual(value_count(got, "missing"), 0)
        self.assertTrue(has_key(got, "tag"))
        self.assertFalse(has_key(got, "missing"))
        self.assertEqual(key_names(got), ["tag", "q"])
        self.assertEqual(key_count(got), 2)
        self.assertEqual(empty_keys(got), ["q"])
        self.assertEqual(filled_keys(got), ["tag"])
        self.assertEqual(last_value(got, "tag"), "b")
        self.assertEqual(last_value(got, "missing", "no"), "no")
        self.assertEqual(repeated_keys(got), ["tag"])
        self.assertEqual(unique_keys(got), ["q"])
        self.assertEqual(got["tag"], ["a", "b"])


        self.assertEqual(unique_count(got), 1)

        self.assertEqual(repeat_count(got), 1)

        self.assertTrue(all_unique({"q": ["1"]}))
        self.assertFalse(all_unique({"tag": ["a", "b"]}))

if __name__ == "__main__":
    unittest.main()
