# Levenshtein Edit Distance interactive CLI using dictionary dispatch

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

    # Space-optimized edit distance computation
    def min_distance(self, word1, word2):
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

    # Reconstruct sequence of edit operations
    def explain_edits(self, word1, word2):
        dp = self._build_dp(word1, word2)
        i, j = len(word1), len(word2)
        steps = []

        while i > 0 or j > 0:
            if i > 0 and j > 0 and word1[i - 1] == word2[j - 1]:
                i -= 1
                j -= 1
            elif i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + 1:
                steps.append(f"Replace '{word1[i - 1]}' with '{word2[j - 1]}' at index {i - 1}")
                i -= 1
                j -= 1
            elif j > 0 and dp[i][j] == dp[i][j - 1] + 1:
                steps.append(f"Insert '{word2[j - 1]}' at index {i}")
                j -= 1
            elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
                steps.append(f"Delete '{word1[i - 1]}' at index {i - 1}")
                i -= 1

        steps.reverse()
        return steps


def read_strings():
    first = input("Enter source string: ")
    second = input("Enter target string: ")
    return first, second


def op_distance(solver):
    w1, w2 = read_strings()
    print("Minimum edit distance:", solver.min_distance(w1, w2))


def op_steps(solver):
    w1, w2 = read_strings()
    steps = solver.explain_edits(w1, w2)
    print(f"Total operations ({len(steps)}):")
    for step in steps:
        print(f"  - {step}")


def main():
    solver = EditDistanceSolver()
    # Dictionary dispatch for clean command routing
    actions = {
        "dist": op_distance,
        "steps": op_steps,
    }

    while True:
        cmd = input("\nCommand (dist/steps/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](solver)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()