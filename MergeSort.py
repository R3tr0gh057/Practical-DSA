# Divide-and-conquer Merge Sort implementation in Python

class MergeSorter:
    def __init__(self):
        pass

    # Recursively split array and merge sorted halves
    def sort(self, arr):
        if len(arr) <= 1:
            return arr[:]

        mid = len(arr) // 2
        left = self.sort(arr[:mid])
        right = self.sort(arr[mid:])
        return self._merge(left, right)

    # Merge two sorted subarrays into one sorted list
    def _merge(self, left, right):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged


def main():
    sorter = MergeSorter()
    raw = input("Enter space-separated integers: ").strip().split()
    nums = [int(x) for x in raw]
    print("Sorted:", sorter.sort(nums))


if __name__ == "__main__":
    main()