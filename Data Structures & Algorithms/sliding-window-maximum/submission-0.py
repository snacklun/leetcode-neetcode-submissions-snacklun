class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == k:
            return [max(nums)]

        result = []
        d1 = deque()
        for i in range(k):
            while d1 and nums[i] >= d1[-1][0]:
                d1.pop()
            d1.append((nums[i], i))
        result.append(max(d1)[0])

        # TODO: Choose how to track each window's maximum.
        for i in range(1, len(nums) - k + 1 , 1):
        # TODO: Slide a window of size k across nums. 
            if d1:
                value, index = d1[0]
                if index < i:
                    d1.popleft()
                while d1 and nums[i+k - 1] >= d1[-1][0]:
                    value, index = d1[-1]
                    d1.pop()
            d1.append((nums[i+k-1], i+k-1))
            result.append(d1[0][0])

        # TODO: Return the maximum from each complete window, in order.
        return result
