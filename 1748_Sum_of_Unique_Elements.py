class solution:
        def sumOfUnique(self, nums: list[int]) -> int:
            count = {}
            for num in nums:
                count[num] = count.get(num, 0) + 1
            
            unique_sum = sum(num for num, freq in count.items() if freq == 1)
            return unique_sum
s=solution()

print(s.sumOfUnique([1,2,3,2]))
class solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        freq=[0]*101
        for i in nums:
            freq[i]+=1
        sum=0
        for i in range(101):
            if freq[i]==1:
                sum+=i
        return sum
s=solution()
print(s.sumOfUnique([1,2,3,2]))