class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        maxed_swaps = len(nums)
        j = 0
        while j < maxed_swaps:

            for i in range(len(nums)):

                if nums[i] == 0:
                    x = nums.pop(i)
                    nums.insert(0, x)
                if nums[i] == 2:
                    x = nums.pop(i)
                    nums.append(x)
            j += 1
        """
        [1, 0, 2]
        """


        