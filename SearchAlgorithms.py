# Search utilities covering linear search and rotated sorted array queries

class SearchEngine:
    def __init__(self):
        pass

    # Return first index of target or -1 if absent
    def linear_search_first(self, arr, target):
        for idx, val in enumerate(arr):
            if val == target:
                return idx
        return -1

    # Return all indices where target appears
    def linear_search_all(self, arr, target):
        return [idx for idx, val in enumerate(arr) if val == target]

    # Find minimum element in a rotated sorted array using binary search
    def find_min_rotated(self, nums):
        if not nums:
            raise ValueError("Array cannot be empty.")

        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                right = mid
            else:
                right -= 1

        return nums[left]

    # Search for target in a rotated sorted array; returns index or -1
    def search_rotated(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


def main():
    engine = SearchEngine()
    rotated = [4, 5, 6, 7, 0, 1, 2]
    print("Minimum in rotated array:", engine.find_min_rotated(rotated))
    print("Index of 0 in rotated array:", engine.search_rotated(rotated, 0))


if __name__ == "__main__":
    main()