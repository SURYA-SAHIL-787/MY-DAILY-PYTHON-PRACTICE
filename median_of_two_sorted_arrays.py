"""
Problem: Median of Two Sorted Arrays
Time Complexity: O(log(min(m, n))) | Space Complexity: O(1)
"""


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    low, high = 0, m

    while low <= high:
        partition_x = (low + high) // 2
        partition_y = (m + n + 1) // 2 - partition_x

        max_left_x = float('-inf') if partition_x == 0 else nums1[partition_x - 1]
        min_right_x = float('inf') if partition_x == m else nums1[partition_x]

        max_left_y = float('-inf') if partition_y == 0 else nums2[partition_y - 1]
        min_right_y = float('inf') if partition_y == n else nums2[partition_y]

        if max_left_x <= min_right_y and max_left_y <= min_right_x:
            if (m + n) % 2 == 0:
                return (max(max_left_x, max_left_y) + min(min_right_x, min_right_y)) / 2
            return float(max(max_left_x, max_left_y))
        elif max_left_x > min_right_y:
            high = partition_x - 1
        else:
            low = partition_x + 1


if __name__ == "__main__":
    # Example 1: Odd total length
    print("Example 1:", find_median_sorted_arrays([1, 3], [2]))          # Output: 2.0
    # Example 2: Even total length
    print("Example 2:", find_median_sorted_arrays([1, 2], [3, 4]))       # Output: 2.5
    # Example 3: One empty array
    print("Example 3:", find_median_sorted_arrays([], [5, 10, 15, 20]))  # Output: 12.5
