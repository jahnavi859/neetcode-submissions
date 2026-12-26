class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr =[]
        for i,num in enumerate(nums):
            arr.append([num,i])
            #num is element and i is index
        arr.sort()
        i=0
        j=len(nums)-1
        while i<j:
            sum = arr[i][0]+arr[j][0]# 0 because retuening element
            if sum == target:
                return [min(arr[i][1],arr[j][1]),max(arr[i][1],arr[j][1])]
            elif sum < target:
                i += 1
            else:
                j -= 1
        return []
  