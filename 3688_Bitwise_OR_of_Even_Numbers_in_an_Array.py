class Solution:
    def evenNumberBitwiseORs(self, nums) -> int:
        res = 0
        for i in nums:
            if i % 2 == 0:
                res =res |  i
        return res
s=Solution()
print(s.evenNumberBitwiseORs([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]))        