"""
Problem: Largest Rectangle in Histogram
Time Complexity: O(n) | Space Complexity: O(n)
"""


def largest_rectangle_area(heights: list[int]) -> int:
    stack = []
    max_area = 0

    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area


if __name__ == "__main__":
    # Example 1: Mixed bar heights
    print("Example 1:", largest_rectangle_area([2, 1, 5, 6, 2, 3]))  # Output: 10
    # Example 2: Two bars with drop
    print("Example 2:", largest_rectangle_area([2, 4]))              # Output: 4
    # Example 3: Uniform heights
    print("Example 3:", largest_rectangle_area([5, 5, 5, 5]))        # Output: 20
