class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        map = {}
        for x in nums:
            map[x] = map.get(x,0)+1
        n = len(nums)
        ans = []
        s = set(nums)
        for x in s:
            if map[x] > n//3:
                ans.append(x)
        return ans