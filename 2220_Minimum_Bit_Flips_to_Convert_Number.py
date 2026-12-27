class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        cnt = 0
        tr = start ^ goal
        print(tr)
        while (tr > 0):
            tr = tr // 2
            cnt += 1
        return cnt
            
s=Solution()
print(s.minBitFlips(3, 4))

