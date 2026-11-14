# Divide-and-conquer Merge Sort with operation counter and dictionary dispatch

class MergeSorter:
    def __init__(self):
        self.comparisons = 0

    # Reset comparison counter before a fresh sort run
    def reset_stats(self):
        self.comparisons = 0

    # Recursively split array and return sorted copy
    def sort(self, arr, descending=False):
        if len(arr) <= 1:
            return arr[:]

        mid = len(arr) // 2
        left = self.sort(arr[:mid], descending)
        right = self.sort(arr[mid:], descending)
        return self._merge(left, right, descending)

    # Merge two sorted slices while tracking comparisons
    def _merge(self, left, right, descending):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            self.comparisons += 1
            take_left = left[i] >= right[j] if descending else left[i] <= right[j]
            if take_left:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged


def read_numbers():
    while True:
        tokens = input("Enter space-separated integers: ").strip().split()
        if not tokens:
            print("Please enter at least one integer.")
            continue
        try:
            return [int(t) for t in tokens]
        except ValueError:
            print("Invalid token found. Enter valid integers only.")


def handle_asc(sorter):
    nums = read_numbers()
    sorter.reset_stats()
    result = sorter.sort(nums, descending=False)
    print(f"Ascending: {result} (comparisons: {sorter.comparisons})")


def handle_desc(sorter):
    nums = read_numbers()
    sorter.reset_stats()
    result = sorter.sort(nums, descending=True)
    print(f"Descending: {result} (comparisons: {sorter.comparisons})")


def main():
    sorter = MergeSorter()
    # Dictionary dispatch for clean command routing
    dispatcher = {
        "asc": handle_asc,
        "desc": handle_desc,
    }

    while True:
        cmd = input("\nEnter command (asc/desc/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in dispatcher:
            dispatcher[cmd](sorter)
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()