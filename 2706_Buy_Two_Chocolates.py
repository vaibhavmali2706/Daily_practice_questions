class Solution:
    def buyChoco(self, prices,money):
        f,s=float('inf'),float('inf')
        for i in prices:
            if i<=f:
                s=f
                f=i
            elif i<=s:
                s=i
        return money-f-s if money>=f+s else money
s=Solution()
print(s.buyChoco([1,2,3],3))

