# Maximum Product Subarray solver tracking both max and min products

class MaxProductSolver:
    def __init__(self):
        pass

    # Return maximum product of any contiguous non-empty subarray
    def max_product(self, nums):
        if not nums:
            raise ValueError("Input array cannot be empty.")

        curr_max = nums[0]
        curr_min = nums[0]
        global_max = nums[0]

        for num in nums[1:]:
            # A negative number can flip min product into max product
            if num < 0:
                curr_max, curr_min = curr_min, curr_max

            curr_max = max(num, curr_max * num)
            curr_min = min(num, curr_min * num)
            global_max = max(global_max, curr_max)

        return global_max


def main():
    solver = MaxProductSolver()
    print("Max product:", solver.max_product([2, 3, -2, 4]))


if __name__ == "__main__":
    main()