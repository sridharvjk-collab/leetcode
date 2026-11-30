class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 10**9 + 7
        dp = [[0, 0, 0], [0, 0, 0]]
        dp[0][0] = 1
        for _ in range(n):
            new_dp = [[0, 0, 0], [0, 0, 0]]
            for a in range(2):
                for l in range(3):
                    val = dp[a][l]
                    if val == 0:
                        continue
                    new_dp[a][0] = (new_dp[a][0] + val) % MOD
                    if a == 0:
                        new_dp[1][0] = (new_dp[1][0] + val) % MOD
                    if l < 2:
                        new_dp[a][l+1] = (new_dp[a][l+1] + val) % MOD
            dp = new_dp

        ans = 0
        for a in range(2):
            for l in range(3):
                ans = (ans + dp[a][l]) % MOD
        return ans