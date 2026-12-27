class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        def func(i, path):
            if i == len(nums):
                res.append(path.copy())
                return
            path.append(nums[i])
            func(i + 1, path)
            path.pop()
            func(i + 1, path)
        func(0, [])
        return sorted(res)

s=Solution()
print(s.subsets([1,2,3]))