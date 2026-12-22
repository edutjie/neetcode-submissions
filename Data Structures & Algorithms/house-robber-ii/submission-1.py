class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def internal_rob(ns):
            prev1, prev2 = 0, 0
            for n in ns:
                prev2, prev1 = prev1, max(prev2 + n, prev1)
            return prev1
        return max(
            internal_rob(nums[1:]),
            internal_rob(nums[:-1])
        )