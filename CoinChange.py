# Dynamic programming Coin Change CLI with coin breakdown and dictionary dispatch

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

    # Reconstruct one valid combination achieving minimum coin count
    def coin_combination(self, amount):
        if amount < 0:
            raise ValueError("Target amount cannot be negative.")
        if amount == 0:
            return []

        dp = [float("inf")] * (amount + 1)
        used = [-1] * (amount + 1)
        dp[0] = 0

        for target in range(1, amount + 1):
            for coin in self.coins:
                if coin <= target and dp[target - coin] + 1 < dp[target]:
                    dp[target] = dp[target - coin] + 1
                    used[target] = coin

        if dp[amount] == float("inf"):
            return None

        combo = []
        curr = amount
        while curr > 0:
            chosen = used[curr]
            combo.append(chosen)
            curr -= chosen
        return combo

    # Count total distinct combinations (order-independent) to make amount
    def count_ways(self, amount):
        if amount < 0:
            raise ValueError("Target amount cannot be negative.")
        ways = [0] * (amount + 1)
        ways[0] = 1

        for coin in self.coins:
            for target in range(coin, amount + 1):
                ways[target] += ways[target - coin]
        return ways[amount]


def read_positive_int(prompt):
    while True:
        try:
            val = int(input(prompt))
            if val >= 0:
                return val
            print("Enter a non-negative integer.")
        except ValueError:
            print("Invalid input. Enter an integer.")


def handle_min(solver):
    amt = read_positive_int("Target amount: ")
    print("Minimum coins:", solver.min_coins(amt))


def handle_combo(solver):
    amt = read_positive_int("Target amount: ")
    combo = solver.coin_combination(amt)
    print("Coins used:", combo if combo is not None else "Impossible with given coins.")


def handle_ways(solver):
    amt = read_positive_int("Target amount: ")
    print("Total combinations:", solver.count_ways(amt))


def main():
    while True:
        tokens = input("Enter coin denominations (space-separated): ").strip().split()
        try:
            coins = [int(t) for t in tokens]
            solver = CoinChangeSolver(coins)
            break
        except (ValueError, TypeError) as err:
            print(f"Error: {err}")

    # Dictionary dispatch for clean mode selection
    operations = {
        "min": handle_min,
        "combo": handle_combo,
        "ways": handle_ways,
    }

    while True:
        cmd = input("\nMode (min/combo/ways/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in operations:
            operations[cmd](solver)
        else:
            print("Invalid mode.")


if __name__ == "__main__":
    main()