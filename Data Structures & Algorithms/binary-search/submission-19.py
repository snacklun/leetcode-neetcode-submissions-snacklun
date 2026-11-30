class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2
            
            # Replace this with your specific condition:
            if nums[mid] >= target:  
                right = mid      # mid could be the answer, keep it in range
            else:
                left = mid + 1   # mid is definitely too small, exclude it

        # When the loop ends, left == right
        if nums[left] != target:
            return -1
        else:
            return left   # or nums[left]