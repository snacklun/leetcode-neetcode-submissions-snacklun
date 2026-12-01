class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def feasible(threshold) -> bool:
            hour = 0
            for pile in piles:
                hour += (pile + threshold - 1) // threshold
                if hour > h:
                    return False
            return True


        left, right = 1, max(piles)
        while left < right:
            mid = left + (right - left) // 2
            if feasible(mid):
                right = mid
            else:
                left = mid + 1
        return left
