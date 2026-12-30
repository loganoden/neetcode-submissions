class Solution:
    def countBadPairs(self, nums: List[int]) -> int:
        # Time: O(n)
        # Space: O(n)

        # Good Pair: j - i = nums[j] - nums[i]
        # nums[i] - i = nums[j] - j

        # (Value - Index): Count
        freq = {}
        total_bad = 0

        for i, n in enumerate(nums):
            current_diff = n - i

            current_good = freq.get(current_diff, 0)
            total_bad += i - current_good

            freq[current_diff] = freq.get(current_diff, 0) + 1

        return total_bad


