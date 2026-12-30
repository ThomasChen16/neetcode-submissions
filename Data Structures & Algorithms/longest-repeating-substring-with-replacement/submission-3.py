class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        char_count = {}
        maxFreq = 0
        maxLength = 0

        for right in range(len(s)):
            # If element not in dict yet, add it with count 1
            char_count[s[right]] = char_count.get(s[right], 0) + 1

            # Get the highest count character
            maxFreq = max(maxFreq, char_count[s[right]])

            # Check if its a valid string window
            # (Total number of characters in the window) - Most frequent count of a character <= number of characters that can be changed
            # Number of characters that need to be changed should be less than or equal to the number of changes we can do
            if (right - left + 1) - maxFreq <= k:
                # Compare it length to current max
                maxLength = max(maxLength, right - left + 1)
            # If not valid:
            # Remove left char count bc isn't in the window range anymore
            # Move the left forward                
            else:
                char_count[s[left]] -= 1
                left += 1

        
        return maxLength