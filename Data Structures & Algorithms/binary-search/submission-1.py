class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        
        while low <= high:
            # Calculate the mid
            mid = low + (high - low) // 2

            # Determine if target is greater or less than mid value
            if target < nums[mid]:
                high = mid - 1
            elif target > nums[mid]:
                low = mid + 1
            else:
                # Exact match
                return mid
            
        return -1
            
