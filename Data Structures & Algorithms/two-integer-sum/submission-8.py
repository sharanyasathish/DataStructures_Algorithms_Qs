class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        indexmap = {}

        for i, num in enumerate(nums):
            indexmap[num] = i

        for i, num in enumerate(nums):
            diff = target-num
            if diff in indexmap and indexmap[diff] != i:
                return [i, indexmap[diff]]

        return []


        