# Divide-and-conquer Merge Sort with ascending/descending order support

class MergeSorter:
    def __init__(self):
        pass

    # Recursively split array using comparator
    def sort(self, arr, descending=False):
        if len(arr) <= 1:
            return arr[:]

        mid = len(arr) // 2
        left = self.sort(arr[:mid], descending)
        right = self.sort(arr[mid:], descending)
        return self._merge(left, right, descending)

    # Merge sorted halves according to sort direction
    def _merge(self, left, right, descending):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            should_take_left = left[i] >= right[j] if descending else left[i] <= right[j]
            if should_take_left:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged


def parse_int_list():
    while True:
        raw = input("Enter integers separated by spaces: ").strip().split()
        if not raw:
            print("List cannot be empty.")
            continue
        try:
            return [int(item) for item in raw]
        except ValueError:
            print("Invalid input. Enter only integers.")


def main():
    sorter = MergeSorter()
    nums = parse_int_list()
    desc = input("Sort descending? (y/n): ").strip().lower() == "y"
    print("Sorted result:", sorter.sort(nums, descending=desc))


if __name__ == "__main__":
    main()