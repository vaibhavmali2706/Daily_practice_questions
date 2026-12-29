class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        dict = {}
        for i in nums:
            if i in dict:
                dict[i] += 1
            else:
                dict[i] = 1
        res = 0
        for key, value in dict.items():
            if value == 2:
                res = res ^ key
        return res  
s=Solution()
print(s.duplicateNumbersXOR([1,2,3,2,4,5,1,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]))

class Solution1:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        res = 0
        seen = set()
        for i in nums:
            if i in seen:
                res = res ^ i
            else:
                seen.add(i)
        return res
    
s=Solution1()
print(s.duplicateNumbersXOR([1,2,3,2,4,5,1,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]))
