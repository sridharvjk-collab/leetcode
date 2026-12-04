class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_words = 0
        for s in sentences:
            max_words = max(max_words, len(s.split()))
        return max_words
        