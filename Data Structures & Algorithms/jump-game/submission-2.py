class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        goal = -1
        for i in range(2,n+1):
            index = -i
            max_jump = nums[index]
            # print(goal)
            if max_jump == 0:
                continue
            for j in range(0,max_jump):
                if index + j + 1 == goal:
                    goal = index
            
        if goal==(-n):
            return True
        else:
            return False
            
