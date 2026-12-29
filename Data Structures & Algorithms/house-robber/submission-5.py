class Solution:
    def rob(self, nums: List[int]) -> int:
        # Time: O(n)
        # Space: O(1)

        one_back = 0
        two_back = 0

        for money in nums:
            current_amt = max(one_back, two_back + money)
            
            two_back = one_back
            one_back = current_amt

        return one_back