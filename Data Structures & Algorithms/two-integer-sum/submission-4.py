class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        copy={}
        for i,num in enumerate(nums):
            copy[num]=i
        for i,n in enumerate(nums):
            difference = target - n
            if difference in copy and copy[difference]!= i:
                return [i,copy[difference]]
        return []
                