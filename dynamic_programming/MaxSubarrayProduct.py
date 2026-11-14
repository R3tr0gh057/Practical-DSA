# Maximum Product Subarray CLI with subarray slice recovery and dictionary dispatch

class MaxProductSolver:
    def __init__(self):
        pass

    # Return maximum contiguous subarray product
    def max_product(self, nums):
        if not nums:
            raise ValueError("Input array cannot be empty.")

        curr_max = nums[0]
        curr_min = nums[0]
        best = nums[0]

        for num in nums[1:]:
            if num < 0:
                curr_max, curr_min = curr_min, curr_max

            curr_max = max(num, curr_max * num)
            curr_min = min(num, curr_min * num)
            if curr_max > best:
                best = curr_max

        return best

    # Return (max_product_value, subarray_slice)
    def max_product_subarray(self, nums):
        if not nums:
            raise ValueError("Input array cannot be empty.")

        curr_max = nums[0]
        curr_min = nums[0]
        best = nums[0]

        start_max = start_min = best_start = best_end = 0

        for idx, num in enumerate(nums[1:], start=1):
            if num < 0:
                curr_max, curr_min = curr_min, curr_max
                start_max, start_min = start_min, start_max

            if num > curr_max * num:
                curr_max = num
                start_max = idx
            else:
                curr_max = curr_max * num

            if num < curr_min * num:
                curr_min = num
                start_min = idx
            else:
                curr_min = curr_min * num

            if curr_max > best:
                best = curr_max
                best_start = start_max
                best_end = idx

        return best, nums[best_start : best_end + 1]


def read_numbers():
    while True:
        tokens = input("Enter space-separated integers: ").strip().split()
        if not tokens:
            print("Array cannot be empty.")
            continue
        try:
            return [int(t) for t in tokens]
        except ValueError:
            print("Invalid input. Enter integers only.")


def handle_value(solver):
    nums = read_numbers()
    print("Maximum product:", solver.max_product(nums))


def handle_subarray(solver):
    nums = read_numbers()
    prod, sub = solver.max_product_subarray(nums)
    print(f"Maximum product: {prod} | Subarray: {sub}")


def main():
    solver = MaxProductSolver()
    # Dictionary dispatch for clean command routing
    actions = {
        "max": handle_value,
        "subarray": handle_subarray,
    }

    while True:
        cmd = input("\nCommand (max/subarray/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](solver)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()