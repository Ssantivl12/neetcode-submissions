class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}

        for i, n in enumerate(nums):
            if (target - n) not in dic:
                dic[n] = i
            else:
                return [dic[target - n], i]
