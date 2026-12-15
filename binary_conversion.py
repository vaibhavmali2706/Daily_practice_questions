class Solution:
    def decimalToBinary(self, n: int):
        if n == 0:
            return "0"
        binary = ""
        while n > 0:
            if n % 2 == 0:
                binary = "0" + binary
            else:
                binary = "1" + binary
            n = n // 2
        return binary
    def binaryToDecimal(self, binary: str):
        decimal = 0
        power = 0
        x=len(binary) - 1
        while x >= 0:
            decimal += int(binary[x]) * (2 ** power)
            power += 1
            x -= 1
        return decimal
    def binaryOnesComplement(self, binary: str):
        ones_complement = ""
        for bit in binary:
            if bit == "0":
                ones_complement += "1"
            else:
                ones_complement += "0"
        return ones_complement
    def binaryTwosComplement(self, binary: str):
        
        s=self.binaryOnesComplement(binary)
        twos_complement = ""
        carry = 1
        for bit in reversed(s):
            if bit == "1" and carry == 1:
                twos_complement = "0" + twos_complement
            elif bit == "0" and carry == 1:
                twos_complement = "1" + twos_complement
                carry = 0
            else:
                twos_complement = bit + twos_complement
                
        return twos_complement
    def binaryAndOperation(self, binary1: str, binary2: str):
        result = ""
        for b1, b2 in zip(binary1, binary2):
            if b1 == "1" and b2 == "1":
                result += "1"
            else:
                result += "0"
        return result
    def binaryOrOperation(self, binary1: str, binary2: str):
        result = ""
        for b1, b2 in zip(binary1, binary2):
            if b1 == "1" or b2 == "1":
                result += "1"
            else:
                result += "0"
        return result
    def binaryXorOperation(self, binary1: str, binary2: str):
        result = ""
        for b1, b2 in zip(binary1, binary2):
            if (b1 == "1" and b2 == "0") or (b1 == "0" and b2 == "1"):
                result += "1"
            else:
                result += "0"
        return result   
    
s=Solution()
n=13
print(s.decimalToBinary(n))
e= "1111"
print(s.binaryToDecimal(e))