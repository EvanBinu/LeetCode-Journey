class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt = 1
        can = nums[0] 
        for i in range(1,len(nums)):
            if can == nums[i]:
                cnt +=1
            else:
                cnt-=1

            if cnt == 0:
                can = nums[i]
                cnt =1
        return can