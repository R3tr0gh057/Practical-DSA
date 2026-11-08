# Levenshtein Edit Distance with operation trace and rolling-row space optimization

class EditDistanceSolver:
    def __init__(self):
        pass

    # Build full DP table for operation reconstruction
    def _build_dp(self, word1, word2):
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j],
                        dp[i][j - 1],
                        dp[i - 1][j - 1],
                    )
        return dp

    # Space-optimized distance calculation using two rows
    def fast_distance(self, word1, word2):
        if len(word1) < len(word2):
            word1, word2 = word2, word1

        prev = list(range(len(word2) + 1))
        for i, ch1 in enumerate(word1, start=1):
            curr = [i] + [0] * len(word2)
            for j, ch2 in enumerate(word2, start=1):
                if ch1 == ch2:
                    curr[j] = prev[j - 1]
                else:
                    curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
            prev = curr
        return prev[-1]

    # Backtrack through DP matrix to list concrete edit steps
    def explain_edits(self, word1, word2):
        dp = self._build_dp(word1, word2)
        i, j = len(word1), len(word2)
        steps = []

        while i > 0 or j > 0:
            if i > 0 and j > 0 and word1[i - 1] == word2[j - 1]:
                i -= 1
                j -= 1
            elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
                steps.append(f"Replace '{word1[i - 1]}' with '{word2[j - 1]}' at pos {i - 1}")
                i -= 1
                j -= 1
            elif j > 0 and dp[i][j] == dp[i][j - 1] + 1:
                steps.append(f"Insert '{word2[j - 1]}' at pos {i}")
                j -= 1
            elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
                steps.append(f"Delete '{word1[i - 1]}' at pos {i - 1}")
                i -= 1

        steps.reverse()
        return steps


def main():
    solver = EditDistanceSolver()
    a, b = "intention", "execution"
    print("Distance:", solver.fast_distance(a, b))
    for step in solver.explain_edits(a, b):
        print(" ", step)


if __name__ == "__main__":
    main()