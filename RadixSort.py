# LSD Radix Sort interactive CLI using dictionary dispatch

class RadixSorter:
    def __init__(self, base=10):
        if base < 2:
            raise ValueError("Radix base must be at least 2.")
        self.base = base

    # Sort any integers (positive, zero, negative)
    def sort(self, nums):
        if len(nums) <= 1:
            return nums[:]

        negatives = [-x for x in nums if x < 0]
        non_negatives = [x for x in nums if x >= 0]

        sorted_neg = [-x for x in reversed(self._sort_non_negative(negatives))]
        sorted_pos = self._sort_non_negative(non_negatives)
        return sorted_neg + sorted_pos

    # Sort non-negative integers via digit passes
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

    # Stable pass on current digit place
    def _counting_sort_by_digit(self, arr, exp):
        buckets = [[] for _ in range(self.base)]
        for num in arr:
            digit = (num // exp) % self.base
            buckets[digit].append(num)

        result = []
        for bucket in buckets:
            result.extend(bucket)
        return result


def read_int_list():
    while True:
        tokens = input("Enter space-separated integers: ").strip().split()
        if not tokens:
            print("Enter at least one integer.")
            continue
        try:
            return [int(t) for t in tokens]
        except ValueError:
            print("Invalid input. Enter integers only.")


def cmd_sort(sorter):
    nums = read_int_list()
    print("Sorted result:", sorter.sort(nums))


def cmd_base(sorter):
    try:
        new_base = int(input("Enter new radix base (>= 2): ").strip())
        sorter.base = RadixSorter(new_base).base
        print(f"Radix base updated to {sorter.base}.")
    except ValueError as err:
        print(f"Error: {err}")


def main():
    sorter = RadixSorter(base=10)
    # Dictionary dispatch for clean command routing
    dispatcher = {
        "sort": cmd_sort,
        "base": cmd_base,
    }

    while True:
        cmd = input("\nCommand (sort/base/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in dispatcher:
            dispatcher[cmd](sorter)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()