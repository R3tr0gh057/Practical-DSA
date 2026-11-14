# Stack-based bracket validator with dictionary dispatch for interactive & batch checks

class BracketValidator:
    def __init__(self):
        # Map closing brackets to matching opening brackets
        self.pairs = {')': '(', ']': '[', '}': '{'}
        self.openers = set(self.pairs.values())

    # Validate bracket balance and ignore non-bracket characters
    def is_valid(self, expression):
        stack = []
        for ch in expression:
            if ch in self.openers:
                stack.append(ch)
            elif ch in self.pairs:
                if not stack or stack[-1] != self.pairs[ch]:
                    return False
                stack.pop()
        return len(stack) == 0

    # Evaluate multiple expressions in sequence
    def validate_batch(self, expressions):
        return {expr: self.is_valid(expr) for expr in expressions}


def run_single(validator):
    expr = input("Enter expression: ").strip()
    print("Result:", "Balanced" if validator.is_valid(expr) else "Unbalanced")


def run_batch(validator):
    while True:
        try:
            count = int(input("How many expressions to test? "))
            if count > 0:
                break
            print("Enter a positive integer.")
        except ValueError:
            print("Invalid input. Enter an integer.")

    samples = [input(f"Expression {i + 1}: ").strip() for i in range(count)]
    results = validator.validate_batch(samples)
    for expr, status in results.items():
        print(f"  {expr} -> {status}")


def main():
    validator = BracketValidator()
    # Dictionary dispatch avoids repetitive if/elif ladders for mode selection
    actions = {
        "single": run_single,
        "batch": run_batch,
    }

    while True:
        mode = input("\nChoose mode (single/batch/exit): ").strip().lower()
        if mode == "exit":
            print("Exiting program.")
            break
        if mode in actions:
            actions[mode](validator)
        else:
            print("Invalid mode.")


if __name__ == "__main__":
    main()