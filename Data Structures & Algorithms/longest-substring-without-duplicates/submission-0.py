class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 1
        char_set = set()
        current_longest = 0

        # Return instantly if string is empty or 1 character
        if len(s) == 0:
            return 0
        elif len(s) == 1:
            return 1
        
        for right in range(len(s)):
            # Shrink the window from the left until teh duplicate is gone
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            # If not duplicate add to set and compare it length
            char_set.add(s[right])
            current_longest = max(current_longest, right - left + 1)
        
        return current_longest