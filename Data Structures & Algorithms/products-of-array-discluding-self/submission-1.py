class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Initialize two empty arrays size of nums
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        final_array = []

        # Loop prefix left to right
        for i in range(1, len(nums)):
            prefix[i] = prefix[i -1] * nums[i-1]

        # Loop suffix from right to left
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        # Combine prefix and suffix
        for i in range(len(nums)):
            final_array.append(prefix[i] * suffix[i])
        
        return final_array
        
