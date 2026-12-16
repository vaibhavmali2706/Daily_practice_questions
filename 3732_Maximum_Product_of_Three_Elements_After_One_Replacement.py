class solution:
    def maximumProduct(self, nums: list[int]) -> int:
        first,sec=0,0
        for i in nums:
            value=abs(i)
            if value>first:
                sec=first
                first=value
            elif value>sec:
                sec=value
            
            
        product=first*sec
        if product>0:
            return product*100000
        else:
            return product*100000*-1
        

s=solution()
print(s.maximumProduct([-5,7,0]))