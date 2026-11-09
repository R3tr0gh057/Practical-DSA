# In-place QuickSort implementation using Lomuto partitioning

class QuickSorter:
    def __init__(self):
        pass

    # Sort list in-place and return sorted reference
    def sort(self, arr):
        if len(arr) > 1:
            self._quicksort(arr, 0, len(arr) - 1)
        return arr

    # Recursively partition subarrays around pivot
    def _quicksort(self, arr, low, high):
        if low < high:
            pivot_idx = self._partition(arr, low, high)
            self._quicksort(arr, low, pivot_idx - 1)
            self._quicksort(arr, pivot_idx + 1, high)

    # Partition elements using rightmost element as pivot
    def _partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1


def main():
    sorter = QuickSorter()
    nums = [34, 7, 23, 32, 5, 62]
    print("Sorted:", sorter.sort(nums[:]))


if __name__ == "__main__":
    main()