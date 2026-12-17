class solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        c = 0
        ws = sum(arr[:k])
        if ws // k >= threshold:
            c += 1
        for i in range(k, len(arr)):
            ws += arr[i] - arr[i - k]
            if ws // k >= threshold:
                c += 1
        return c
s=solution()
print(s.numOfSubarrays([2,2,2,2,5,5,5,8], 3, 4))