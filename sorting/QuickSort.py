# QuickSort interactive CLI using dictionary dispatch

import random


class QuickSorter:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.swaps = 0
        self.partitions = 0

    # Reset run metrics
    def reset_metrics(self):
        self.swaps = 0
        self.partitions = 0

    # Sort input list and return new sorted list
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


def run_random(sorter):
    nums = read_int_list()
    result = sorter.sort(nums, randomize=True)
    print(f"Sorted (randomized pivot): {result}")
    print(f"Partitions: {sorter.partitions} | Swaps: {sorter.swaps}")


def run_fixed(sorter):
    nums = read_int_list()
    result = sorter.sort(nums, randomize=False)
    print(f"Sorted (last-element pivot): {result}")
    print(f"Partitions: {sorter.partitions} | Swaps: {sorter.swaps}")


def main():
    sorter = QuickSorter()
    # Dictionary dispatch for clean command routing
    modes = {
        "rand": run_random,
        "fixed": run_fixed,
    }

    while True:
        cmd = input("\nPivot mode (rand/fixed/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in modes:
            modes[cmd](sorter)
        else:
            print("Invalid mode.")


if __name__ == "__main__":
    main()