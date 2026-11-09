# QuickSort with randomized pivot selection and swap/partition metrics

import random


class QuickSorter:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.swaps = 0
        self.partitions = 0

    # Reset counters before a sort run
    def reset_metrics(self):
        self.swaps = 0
        self.partitions = 0

    # Sort a copy of input list and return sorted result
    def sort(self, arr, randomize=True):
        data = arr[:]
        self.reset_metrics()
        if len(data) > 1:
            self._quicksort(data, 0, len(data) - 1, randomize)
        return data

    def _quicksort(self, arr, low, high, randomize):
        if low < high:
            pivot_idx = self._partition(arr, low, high, randomize)
            self._quicksort(arr, low, pivot_idx - 1, randomize)
            self._quicksort(arr, pivot_idx + 1, high, randomize)

    def _partition(self, arr, low, high, randomize):
        self.partitions += 1
        if randomize:
            rand_idx = self.rng.randint(low, high)
            arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
            if rand_idx != high:
                self.swaps += 1

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    self.swaps += 1

        if i + 1 != high:
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            self.swaps += 1
        return i + 1


def main():
    sorter = QuickSorter(seed=42)
    sample = [10, 80, 30, 90, 40, 50, 70]
    ordered = sorter.sort(sample, randomize=True)
    print("Sorted:", ordered)
    print(f"Partitions: {sorter.partitions} | Swaps: {sorter.swaps}")


if __name__ == "__main__":
    main()