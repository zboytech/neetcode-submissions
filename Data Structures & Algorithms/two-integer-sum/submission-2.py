class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index = []
        for i in range(len(nums)):
            if len(index) == 2:
                break
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    index.append(i)
                    index.append(j)
                if len(index) == 2:
                    break
        return index
        