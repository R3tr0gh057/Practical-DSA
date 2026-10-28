# Dynamic programming Coin Change solver for minimum coins needed

class CoinChangeSolver:
    def __init__(self, coins):
        if not coins or any(c <= 0 for c in coins):
            raise ValueError("Coins must be a non-empty list of positive integers.")
        self.coins = sorted(set(coins))

    # Return minimum coins required to form amount, or -1 if impossible
    def min_coins(self, amount):
        if amount < 0:
            raise ValueError("Target amount cannot be negative.")
        if amount == 0:
            return 0

        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for target in range(1, amount + 1):
            for coin in self.coins:
                if coin <= target and dp[target - coin] != float("inf"):
                    dp[target] = min(dp[target], dp[target - coin] + 1)

        return -1 if dp[amount] == float("inf") else dp[amount]


def main():
    solver = CoinChangeSolver([1, 2, 5])
    print("Min coins for 11:", solver.min_coins(11))


if __name__ == "__main__":
    main()