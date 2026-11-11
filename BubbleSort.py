# Bubble Sort implementation with early termination on already-sorted passes

class BubbleSorter:
    def __init__(self):
        self.passes = 0
        self.swaps = 0

    # Reset counters before sorting
    def reset_stats(self):
        self.passes = 0
        self.swaps = 0

    # Sort a copy of input list; stops early if a pass makes zero swaps
    def sort(self, arr, descending=False):
        data = arr[:]
        self.reset_stats()
        n = len(data)

        for i in range(n - 1):
            self.passes += 1
            swapped = False
            for j in range(n - 1 - i):
                should_swap = data[j] < data[j + 1] if descending else data[j] > data[j + 1]
                if should_swap:
                    data[j], data[j + 1] = data[j + 1], data[j]
                    self.swaps += 1
                    swapped = True
            if not swapped:
                break

        return data


def main():
    sorter = BubbleSorter()
    nums = [5, 1, 4, 2, 8]
    print("Sorted:", sorter.sort(nums))


if __name__ == "__main__":
    main()