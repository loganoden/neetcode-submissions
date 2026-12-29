class Solution:
    def minimumSteps(self, s: str) -> int:
        # Time: O(n)
        # Space: O(n)

        min_zero_left = 0
        count_zero = 0
        count_one = 0

        for i, n in enumerate(s):
            if n == '0':
                min_zero_left += count_one
                count_zero += 1
            else:
                count_one += 1
        
        return min_zero_left
            
            
