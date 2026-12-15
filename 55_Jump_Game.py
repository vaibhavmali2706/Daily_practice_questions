class Solution:
    def canJump(self, nums) -> bool:
        max_reachable = 0
        for i, jump in enumerate(nums):
            if i > max_reachable:
                return False
            max_reachable = max(max_reachable, i + jump)
        return True
s=Solution()
print(s.canJump([2,3,1,1,4]))
