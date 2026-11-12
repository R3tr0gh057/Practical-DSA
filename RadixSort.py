# LSD Radix Sort using stable counting sort per digit place

class RadixSorter:
    def __init__(self, base=10):
        if base < 2:
            raise ValueError("Radix base must be at least 2.")
        self.base = base

    # Sort non-negative integers by processing least-significant to most-significant digit
    def sort_non_negative(self, nums):
        if len(nums) <= 1:
            return nums[:]
        if any(x < 0 for x in nums):
            raise ValueError("sort_non_negative requires non-negative integers.")

        arr = nums[:]
        max_val = max(arr)
        exp = 1

        while max_val // exp > 0:
            arr = self._counting_sort_by_digit(arr, exp)
            exp *= self.base

        return arr

    # Stable bucket/counting pass on digit at place value `exp`
    def _counting_sort_by_digit(self, arr, exp):
        buckets = [[] for _ in range(self.base)]
        for num in arr:
            digit = (num // exp) % self.base
            buckets[digit].append(num)

        flattened = []
        for bucket in buckets:
            flattened.extend(bucket)
        return flattened


def main():
    sorter = RadixSorter()
    sample = [170, 45, 75, 90, 802, 24, 2, 66]
    print("Sorted:", sorter.sort_non_negative(sample))


if __name__ == "__main__":
    main()