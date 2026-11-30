class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        n = len(score)
        ans = [""] * n
        sorted_idx = sorted(range(n), key=lambda i: score[i], reverse=True)
        for rank, idx in enumerate(sorted_idx):
            if rank == 0:
                ans[idx] = "Gold Medal"
            elif rank == 1:
                ans[idx] = "Silver Medal"
            elif rank == 2:
                ans[idx] = "Bronze Medal"
            else:
                ans[idx] = str(rank + 1)
        return ans