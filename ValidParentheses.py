# Stack-based bracket validator using dictionary mapping for clean lookup

class BracketValidator:
    def __init__(self):
        # Map closing brackets to matching opening brackets
        self.pairs = {')': '(', ']': '[', '}': '{'}

    # Validate bracket balance using a stack
    def is_valid(self, expression):
        stack = []
        for ch in expression:
            if ch in self.pairs.values():
                stack.append(ch)
            elif ch in self.pairs:
                if not stack or stack[-1] != self.pairs[ch]:
                    return False
                stack.pop()
        return len(stack) == 0


def main():
    validator = BracketValidator()
    expr = input("Enter bracket expression: ").strip()
    print("Valid:", validator.is_valid(expr))


if __name__ == "__main__":
    main()