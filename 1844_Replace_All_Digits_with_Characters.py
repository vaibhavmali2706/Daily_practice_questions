class solution:
    def replaceDigits(self, s: str) -> str:
        res=""
        for i in range(len(s)):
            if i%2==0:
                res+=s[i]
            else:
                res+=chr(ord(s[i-1])+int(s[i]))
        return res
    def replaceDigits(self, s: str) -> str:
        res=list(s)
        for i in range(1,len(s),2):
            res[i]=chr(ord(s[i-1])+int(s[i]))
        return ''.join(res)
        

s=solution()
print(s.replaceDigits("a1c1e1"))