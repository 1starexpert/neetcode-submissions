class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 0:
            return 1
        arr = []
        for i in range(n + 1):
            arr.append(0)
        arr[1] = 1

        arr[2] = 2

        for i in range(3, n + 1):
            arr[i] = arr[i - 1] + arr[i - 2]
        return arr[i]
        