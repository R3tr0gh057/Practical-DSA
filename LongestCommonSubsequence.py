# Longest Common Subsequence (LCS) interactive CLI using dictionary dispatch

class LCSSolver:
    def __init__(self):
        pass

    # Build DP matrix for sequence reconstruction
    def _build_table(self, s1, s2):
        m, n = len(s1), len(s2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s1[i - 1] == s2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp

    # Space-optimized LCS length computation
    def lcs_length(self, s1, s2):
        if len(s1) < len(s2):
            s1, s2 = s2, s1

        prev = [0] * (len(s2) + 1)
        for ch1 in s1:
            curr = [0] * (len(s2) + 1)
            for j, ch2 in enumerate(s2, start=1):
                if ch1 == ch2:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = max(prev[j], curr[j - 1])
            prev = curr
        return prev[-1]

    # Reconstruct an LCS string from the DP table
    def lcs_sequence(self, s1, s2):
        dp = self._build_table(s1, s2)
        i, j = len(s1), len(s2)
        chars = []

        while i > 0 and j > 0:
            if s1[i - 1] == s2[j - 1]:
                chars.append(s1[i - 1])
                i -= 1
                j -= 1
            elif dp[i - 1][j] >= dp[i][j - 1]:
                i -= 1
            else:
                j -= 1

        chars.reverse()
        return "".join(chars)


def prompt_pair():
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    return s1, s2


def run_length(solver):
    s1, s2 = prompt_pair()
    print("LCS length:", solver.lcs_length(s1, s2))


def run_sequence(solver):
    s1, s2 = prompt_pair()
    seq = solver.lcs_sequence(s1, s2)
    print(f"LCS sequence: '{seq}' (length: {len(seq)})")


def main():
    solver = LCSSolver()
    # Dictionary dispatch for clean command routing
    dispatcher = {
        "length": run_length,
        "seq": run_sequence,
    }

    while True:
        cmd = input("\nOperation (length/seq/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in dispatcher:
            dispatcher[cmd](solver)
        else:
            print("Invalid operation.")


if __name__ == "__main__":
    main()