class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        setList = set()
        for i in range(len(nums)):
            if nums[i] not in setList:
                setList.add(nums[i])
            else:
                return nums[i]