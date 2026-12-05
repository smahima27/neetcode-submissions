class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1={}
        for i in range(0,len(nums)):
            if target-nums[i] in dict1:
                if i!=dict1[target-nums[i]]:
                    return [dict1[target-nums[i]],i]
            else:
                dict1[nums[i]]=i
            
        