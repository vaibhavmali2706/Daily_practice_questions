class solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l,r=0,len(nums)-1
        while l<r:
            mid=(l+r)//2
            if nums[mid]<nums[mid+1]:
                l=mid+1
            else:
                r=mid
        return l    
s=solution()
print(s.findPeakElement([1,2,3,1]))
class solution:
    def findPeakElement(self, nums: list[int]) -> int:
        stack=[]
        for i in range(len(nums)):
            if stack and nums[stack[-1]]>nums[i]:
                return stack[-1]
            stack.append(i)
        if not stack:
            return -1
s=solution()
print(s.findPeakElement([1,2,3,1]))