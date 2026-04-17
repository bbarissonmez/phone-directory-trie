import unittest
from phone_directory import PhoneDictionary, RWayTrie

class TestRWayTrie(unittest.TestCase):
    def setUp(self):
        self.trie = RWayTrie()
        self.entries = {
            "alice": "111",
            "alina": "112",
            "albert": "113",
            "bob": "221",
            "bobby": "222",
            "carol": "331",
            "charlie": "332",
            "david": "441",
            "diana": "442",
            "emma": "551"
        }

        for name, number in self.entries.items():
            self.trie.put(name, number)

    def test_get_existing_key(self):
        self.assertEqual(self.trie.get("alice"), "111")
        self.assertEqual(self.trie.get("bob"), "221")
        self.assertEqual(self.trie.get("emma"), "551")

    def test_get_non_existing_key(self):
        self.assertIsNone(self.trie.get("alex"))
        self.assertIsNone(self.trie.get("car"))
        self.assertIsNone(self.trie.get("zoe"))

    def test_keys_with_prefix_multiple_matches(self):
        self.assertEqual(
            self.trie.keys_with_prefix("al"),
            ["albert", "alice", "alina"]
        )

    def test_keys_with_prefix_exact_and_longer_match(self):
        self.assertEqual(
            self.trie.keys_with_prefix("bob"),
            ["bob", "bobby"]
        )

    def test_keys_with_prefix_single_match(self):
        self.assertEqual(
            self.trie.keys_with_prefix("car"),
            ["carol"]
        )

    def test_keys_with_prefix_no_match(self):
        self.assertEqual(
            self.trie.keys_with_prefix("z"),
            []
        )

    def test_keys_with_empty_prefix_returns_all(self):
        self.assertEqual(
            self.trie.keys_with_prefix(""),
            ["albert", "alice", "alina", "bob", "bobby", "carol", "charlie", "david", "diana", "emma"]
        )


class TestPhoneDictionary(unittest.TestCase):
    def setUp(self):
        self.phone_dict = PhoneDictionary(
            ["alice", "alina", "albert", "bob", "bobby", "carol", "charlie", "david", "diana", "emma"],
            ["111", "112", "113", "221", "222", "331", "332", "441", "442", "551"]
        )

    def test_lookup_exact_name(self):
        self.assertEqual(self.phone_dict.lookup("alice"), "111")
        self.assertEqual(self.phone_dict.lookup("bobby"), "222")
        self.assertEqual(self.phone_dict.lookup("emma"), "551")

    def test_lookup_missing_name(self):
        self.assertIsNone(self.phone_dict.lookup("zoe"))

    def test_suggestions_multiple(self):
        self.assertEqual(
            self.phone_dict.suggestions("al"),
            ["albert", "alice", "alina"]
        )

    def test_suggestions_exact_and_longer(self):
        self.assertEqual(
            self.phone_dict.suggestions("bob"),
            ["bob", "bobby"]
        )

    def test_suggestions_single(self):
        self.assertEqual(
            self.phone_dict.suggestions("char"),
            ["charlie"]
        )

    def test_suggestions_none(self):
        self.assertEqual(
            self.phone_dict.suggestions("x"),
            []
        )

    def test_search_exact_match(self):
        result = self.phone_dict.search("emma")
        self.assertEqual(result["match_type"], "exact")
        self.assertEqual(result["phone_number"], "551")

    def test_search_prefix_match(self):
        result = self.phone_dict.search("al")
        self.assertEqual(result["match_type"], "prefix")
        self.assertEqual(result["suggestions"], ["albert", "alice", "alina"])

    def test_search_no_match(self):
        result = self.phone_dict.search("zzz")
        self.assertEqual(result["match_type"], "prefix")
        self.assertEqual(result["suggestions"], [])

    def test_constructor_invalid_input_lengths(self):
        with self.assertRaises(ValueError):
            PhoneDictionary(["alice", "bob"], ["111"])

if __name__ == "__main__":
    unittest.main()