class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        #x + num = target
        #num = target - x
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return[seen[complement], i]
            seen[num] = i

        return []



        