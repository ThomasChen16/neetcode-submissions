class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Check if s1 > s2 if so return False
        if len(s1) > len(s2):
            return False

        # Keep count of s1's char frequency
        char_count = {}
        left = 0

        # Count char frequency
        for char in s1:
            char_count[char] = char_count.get(char, 0) + 1
        
        
        # Check intial window
        for i in range(len(s1)):
            char_count[s2[i]] = char_count.get(s2[i], 0) - 1

        # Check if initial window matches
        if all(count == 0 for count in char_count.values()):
            return True
        
        # Check windows when start moving
        for right in range(len(s1), len(s2)):
            # decrement the count for the incoming character
            char_count[s2[right]] = char_count.get(s2[right], 0) - 1

            # increment the count for the outgoing character
            char_count[s2[left]] = char_count.get(s2[left], 0) + 1

            # move left point
            left += 1

            # if window character matches return True
            if all(count == 0 for count in char_count.values()):
                return True
            
        return False




    
            

        