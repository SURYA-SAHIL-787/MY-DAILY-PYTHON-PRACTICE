"""
Problem: Edit Distance (Levenshtein Distance)
Time Complexity: O(m * n) | Space Complexity: O(m * n)
"""


def min_distance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Delete
                    dp[i][j - 1],      # Insert
                    dp[i - 1][j - 1]   # Replace
                )

    return dp[m][n]


if __name__ == "__main__":
    # Example 1: Standard transformation
    print("Example 1:", min_distance("horse", "ros"))            # Output: 3
    # Example 2: Longer word transformation
    print("Example 2:", min_distance("intention", "execution"))  # Output: 5
    # Example 3: Identical strings
    print("Example 3:", min_distance("python", "python"))        # Output: 0
