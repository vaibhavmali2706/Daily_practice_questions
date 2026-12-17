class solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        stack = []
        for i in range(len(arr)):
            if stack and arr[stack[-1]] > arr[i]:
                return stack[-1]
            stack.append(i)
        if not stack:
            return -1
s=solution()
print(s.peakIndexInMountainArray([0,10,5,2]))

class solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        l,r=0,len(arr)-1
        while l<r:
            mid=(l+r)//2
            if arr[mid]<arr[mid+1]:
                l=mid+1
            else:
                r=mid
        return l
    
s=solution()
print(s.peakIndexInMountainArray([0,10,5,2]))