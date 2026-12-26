class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n == 2:
            return 1

        t0 = 0
        t1 = 1
        t2 = 1

        for i in range(3, n + 1):
           tn = t0 + t1 + t2
           temp = t2
           temp2 = t1
           t2 = tn
           t1 = temp
           t0 = temp2
        return tn

