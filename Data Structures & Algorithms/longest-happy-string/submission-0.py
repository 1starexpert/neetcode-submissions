class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        import heapq

        heap = []
        if a > 0:
            heapq.heappush(heap, (-a, "a"))
        if b > 0:
            heapq.heappush(heap, (-b, "b"))
        if c > 0:
            heapq.heappush(heap, (-c, "c"))

        s = ''
        while heap:
            biggest = heapq.heappop(heap)
            print("String:", s)
            print("Biggest:", biggest)
            print("Heap:", heap)
            if len(s) >= 2 and biggest[1] == s[-1] and biggest[1] == s[-2]:
                if not heap:
                    break
                second_biggest = heapq.heappop(heap)
                s += second_biggest[1]
                new_value = 1 + second_biggest[0]

                if new_value != 0:
                    heapq.heappush(heap, (new_value, second_biggest[1]))
                heapq.heappush(heap, biggest)
            else:
                s += biggest[1]
                new_value = biggest[0] + 1
                if new_value != 0:
                    heapq.heappush(heap, (new_value, biggest[1]))
        return s
