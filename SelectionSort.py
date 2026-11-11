# Selection Sort implementation finding minimum/maximum per pass

class SelectionSorter:
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

    # Reset run metrics
    def reset_stats(self):
        self.comparisons = 0
        self.swaps = 0

    # Sort a copy of input list in ascending or descending order
    def sort(self, arr, descending=False):
        data = arr[:]
        self.reset_stats()
        n = len(data)

        for i in range(n - 1):
            target_idx = i
            for j in range(i + 1, n):
                self.comparisons += 1
                is_better = data[j] > data[target_idx] if descending else data[j] < data[target_idx]
                if is_better:
                    target_idx = j

            if target_idx != i:
                data[i], data[target_idx] = data[target_idx], data[i]
                self.swaps += 1

        return data


def main():
    sorter = SelectionSorter()
    nums = [64, 25, 12, 22, 11]
    print("Sorted:", sorter.sort(nums))


if __name__ == "__main__":
    main()