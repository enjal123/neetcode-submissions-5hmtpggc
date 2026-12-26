class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        key = {}

        for index, num in enumerate(nums):

            needed = target - num

            if needed in key:
                return [key[needed], index]
            else:
                key[num] = index

