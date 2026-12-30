class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Convert nums to a set
        nums_set = set(nums)
        best_length = 0

        for num in nums_set:
            # Identify starting values
            if num - 1 not in nums_set:
                current_length = 1

                # Checks if the next value (num + current_length) in the set
                while num + current_length in nums_set:
                    current_length += 1

                # Compare length when sequence ends
                best_length = max(best_length, current_length)
        
        return best_length


