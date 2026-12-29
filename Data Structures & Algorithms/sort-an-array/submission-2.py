class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        heap = []

        for n in nums:
            heapq.heappush(heap, n)

        arr = []

        for n in nums:
            arr.append(heapq.heappop(heap))
        nums = arr
        return nums