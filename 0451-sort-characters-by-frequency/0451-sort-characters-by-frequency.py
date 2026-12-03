class Solution:
    def frequencySort(self, s: str) -> str:
        count = {}
        for ch in s:
            if ch in count:
                count[ch] += 1
            else:
                count[ch] = 1
        sorted_chars = sorted(count.items(), key=lambda x: x[1], reverse=True)
        ans = ""
        for ch, freq in sorted_chars:
            ans += ch * freq
        return ans
        