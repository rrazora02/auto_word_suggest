import re
import heapq
from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False
        self.frequency = 0
        self.word = None

class AutocompleteTrie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word, freq=1):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_word = True
        node.frequency += freq
        node.word = word

    def build_from_corpus(self, text):
        words = re.findall(r"[a-zA-Z']+", text.lower())
        freq = defaultdict(int)
        for w in words:
            freq[w] += 1
        for w, f in freq.items():
            self.insert(w, f)
        return freq

    def _find_node(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def _collect_words(self, node):
        stack = [node]
        results = []
        while stack:
            cur = stack.pop()
            if cur.is_word:
                results.append((cur.frequency, cur.word))
            for child in cur.children.values():
                stack.append(child)
        return results

    def autocomplete(self, prefix, k=5):
        node = self._find_node(prefix)
        if not node:
            return []
        words = self._collect_words(node)
        topk = heapq.nsmallest(k, words, key=lambda x: (-x[0], x[1]))
        return [w for f, w in topk]


if __name__ == "__main__":
    print("📘 Building Word Auto-Completion Engine...")

    sample_text = """
    Python is a powerful programming language. Python programming is fun and Python is widely used in data science.
    People use Python for machine learning, web development, scripting, automation, and more.
    The popularity of Python has grown a lot. Machine learning with Python can be easy for beginners.
    """

    engine = AutocompleteTrie()
    engine.build_from_corpus(sample_text)

    extra_words = {
        "pythonista": 4,
        "pycharm": 2,
        "pytorch": 6,
        "pytest": 3,
        "pyramid": 1,
        "pyplot": 2
    }
    for w, f in extra_words.items():
        engine.insert(w, f)

    print("\n✅ Engine ready! Type a prefix to get autocomplete suggestions.")
    print("Type 'exit' to quit.\n")

    while True:
        prefix = input("Enter prefix: ").strip().lower()
        if prefix == "exit":
            break
        suggestions = engine.autocomplete(prefix, k=5)
        if suggestions:
            print("Suggestions:", suggestions)
        else:
            print("No suggestions found.")
