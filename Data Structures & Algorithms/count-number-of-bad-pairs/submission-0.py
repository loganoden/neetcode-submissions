class Solution:
    def countBadPairs(self, nums: List[int]) -> int:
        # Time: 
        # Space:

        num_bad_pairs = 0

        # Sort then two pointer
        [-2, -1, 1, 2, 3]

        left, right = 0, len(nums) - 1

        while left < right:
            val_diff = nums[right] - nums[left]
            ind_diff = right - left

            if val_diff == ind_diff:
                right -= 1
            # When we decrease right, val_diff goes down
            elif val_diff > ind_diff:
                num_bad_pairs += 1
                right -= 1
            else:
                num_bad_pairs += 1
                left += 1

        return num_bad_pairs
    