class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Slowest possible eating rate
        left = 1
        # The fastest rate we ever need, since Kko can finish any pile in one hour at this rate
        right = max(piles)
        # best current result (gets updated each iteration until reaches end)
        result = right

        while left <= right:
            mid = left + (right - left) // 2
            # hours reset each iteration
            hours = 0

            for pile in piles:
                # sum of hours for each rounded up pile
                hours += math.ceil(pile / mid)

            # Koko eats too slow
            if hours > h:
                # Increase eat rate
                left = mid + 1
            # Koko eats fast enough
            else:
                # Save current eating rate and see if can minimize
                result = mid
                right = mid - 1
        
        return result