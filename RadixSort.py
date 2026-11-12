# LSD Radix Sort supporting negative, zero, and positive integers

class RadixSorter:
    def __init__(self, base=10):
        if base < 2:
            raise ValueError("Radix base must be at least 2.")
        self.base = base

    # Sort any list of integers by splitting negatives and non-negatives
    def sort(self, nums):
        if len(nums) <= 1:
            return nums[:]

        negatives = [-x for x in nums if x < 0]
        non_negatives = [x for x in nums if x >= 0]

        sorted_neg = [-x for x in reversed(self._sort_non_negative(negatives))]
        sorted_pos = self._sort_non_negative(non_negatives)
        return sorted_neg + sorted_pos

    # Sort non-negative integers digit by digit
    def _sort_non_negative(self, nums):
        if len(nums) <= 1:
            return nums[:]

        arr = nums[:]
        max_val = max(arr)
        exp = 1

        while max_val // exp > 0:
            arr = self._counting_sort_by_digit(arr, exp)
            exp *= self.base

        return arr

    # Stable digit pass using buckets
    def _counting_sort_by_digit(self, arr, exp):
        buckets = [[] for _ in range(self.base)]
        for num in arr:
            digit = (num // exp) % self.base
            buckets[digit].append(num)

        result = []
        for bucket in buckets:
            result.extend(bucket)
        return result


def main():
    sorter = RadixSorter()
    sample = [329, -457, 657, 0, -436, 839, 436, 720, 355, -29]
    print("Sorted (with negatives):", sorter.sort(sample))


if __name__ == "__main__":
    main()