class solution:
    def AliceWinGame(self,n: int) -> bool:
        taken ,turn =10,0
        while n>=taken:
            n-=taken
            taken-=1
            turn+=1
        return turn%2==1
    
S=solution()
print(S.AliceWinGame(10))
