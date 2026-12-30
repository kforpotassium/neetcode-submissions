class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_nums={}
        i=0
        for num in nums:
            if target-num in dict_nums:
                return [dict_nums[target-num],i]
            dict_nums[num]=i
            i+=1
            