class solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if len(nums)==1:
            return float(nums[0])
        ws=sum(nums[:k])
        max_sum=0
        for i in range(k,len(nums)):
            ws+=nums[i]-nums[i-k]
            max_sum=max(max_sum,ws)
            
        return max_sum/k
s=solution()
print(s.findMaxAverage([5], 1))
