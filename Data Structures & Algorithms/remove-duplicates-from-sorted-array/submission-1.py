class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        if len(nums) == 0:
            return 0
        if len(nums) == 2:
            if nums[0] != nums[1]:
                return 2
                
        l = 0
        r = 1

        while r < len(nums) - 1:
            if nums[l] != nums[r]:
                l += 1
                r += 1
            if nums[l] == nums[r]:
                nums.pop(l)

            """
                l   r 
            [2, 10, 30]
            """
        if r > len(nums) - 1:
            return len(nums)
        if nums[l] == nums[r]:
            nums.pop(l)
        return len(nums)
    