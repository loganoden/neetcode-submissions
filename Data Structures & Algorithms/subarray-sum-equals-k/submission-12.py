class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n)
        # Space: O(n)

        # Return total # of subarrays whose sum equals k

        # An empty prefix has a sum of 0 and occurs once
        seen = {0: 1}

        current_prefix = 0
        total = 0

        for n in nums:
            current_prefix += n
            needed = current_prefix - k

            # How many times in past have we seen a prefix subarray equal to needed
            total += seen.get(needed, 0)

            seen[current_prefix] = seen.get(current_prefix, 0) + 1

        return total
        
        