class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        res=[]
        for i in range(n):
            res.append(start + 2 * i)
        a=0
        for i in res:
            a = a ^ i
        return a
s=Solution()
print(s.xorOperation(12,3))
class Solution1:
    def xorOperation(self, n: int, start: int) -> int:
        a = 0
        for i in range(n):
            a = a ^ (start + 2 * i)
        return a
s=Solution1()
print(s.xorOperation(12,3))

class Solution2:
    def xorOperation(self, n: int, start: int) -> int:
        res=[]
        for i in range(n):
            res.append(start+(2*i))
        r=res[0]
        for i in range(1,n):
            r=r^res[i]
        return r
s=Solution2()
print(s.xorOperation(12,3)) 

