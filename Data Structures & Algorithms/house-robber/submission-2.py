class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        Brute force attempt:
        """
        arr = []
        for i in range(len(nums)):
            arr.append(0)
        
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        arr[0] = nums[0]
        arr[1] = nums[1]
        arr[2] = nums[0] + nums[2]

        for i in range(3, len(nums)):
            arr[i] = nums[i] + max(arr[i - 2], arr[i - 3])
        return max(arr[i], arr[i - 1])

         
        