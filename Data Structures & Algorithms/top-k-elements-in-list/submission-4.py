class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict={}
        for num in nums:
            count_dict[num] = count_dict.get(num,0) + 1
        
        bucket=[[] for _ in range(len(nums)+1)]
        for num,count in count_dict.items():
            bucket[count].append(num)
        
        result=[]
        for count in range(len(nums),0,-1):
            for num in bucket[count]:
                result.append(num)
                if len(result)==k:
                    return result
