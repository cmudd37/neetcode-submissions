class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        hm = {}

        for i, n in enumerate(numbers):
            comp = target - n
            if comp in hm:
                return [hm[comp], i + 1]
            hm[n] = i + 1
