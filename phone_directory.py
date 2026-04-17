from typing import Any

RADIX = 256

class Node:
    def __init__(self):
        self.value: Any = None
        self.children: list["Node | None"] = [None for _ in range(RADIX)]

class RWayTrie:
    def __init__(self):
        self.root = Node()

    def put(self, key: str, value: Any) -> None:
        self.root = self.__put(self.root, key, value, 0)

    def __put(self, node: "Node | None", key: str, value: Any, d: int) -> Node:
        if node is None:
            node = Node()

        if d == len(key):
            node.value = value
            return node

        c = key[d]
        node.children[ord(c)] = self.__put(node.children[ord(c)], key, value, d + 1)
        return node

    def get(self, key: str) -> Any:
        node = self.__get(self.root, key, 0)
        if node is None:
            return None
        return node.value

    def get_node(self, key: str) -> "Node | None":
        return self.__get(self.root, key, 0)

    def __get(self, node: "Node | None", key: str, d: int) -> "Node | None":
        if node is None:
            return None

        if d == len(key):
            return node

        c = key[d]
        return self.__get(node.children[ord(c)], key, d + 1)

    def keys_with_prefix(self, prefix: str) -> list[str]:
        prefix_node = self.get_node(prefix)
        results: list[str] = []
        self._collect(prefix_node, prefix, results)
        return results

    def _collect(self, node: "Node | None", prefix: str, results: list[str]) -> None:
        if node is None:
            return

        if node.value is not None:
            results.append(prefix)

        for c in range(RADIX):
            self._collect(node.children[c], prefix + chr(c), results)

class PhoneDictionary:
    def __init__(self, names: list[str], phone_numbers: list[str]):
        if len(names) != len(phone_numbers):
            raise ValueError("Not every name has a phone number.")

        self.trie = RWayTrie()

        for name, number in zip(names, phone_numbers):
            self.trie.put(name, number)

    def lookup(self, name: str) -> str | None:
        return self.trie.get(name)

    def suggestions(self, prefix: str) -> list[str]:
        return self.trie.keys_with_prefix(prefix)

    def search(self, text: str) -> dict[str, str | list[str] | None]:
        """
        Returns either:
        - exact phone number if text is a full match
        - suggestions list if text is only a prefix
        """
        exact_match = self.lookup(text)
        if exact_match is not None:
            return {"match_type": "exact", "phone_number": exact_match}

        return {"match_type": "prefix", "suggestions": self.suggestions(text)}

    def start(self) -> None:
        while True:
            prefix = input("Enter current prefix: ").strip()

            result = self.search(prefix)

            if result["match_type"] == "exact":
                print(f"Phone number: {result['phone_number']}")
                return

            suggestions = result["suggestions"]
            if not suggestions:
                print("No matches found.")
            else:
                print("Suggestions:", suggestions)


if __name__ == "__main__":
    phone_dict = PhoneDictionary(
        ["abac", "acam", "alan", "aban"],
        ["1", "2", "3", "4"]
    )
    phone_dict.start()