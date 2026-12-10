class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        streak = 0
        for num in nums_set:
            if num-1 not in nums_set:
                current_streak = 1
                current_num = num
                while current_num+1 in nums_set:
                    current_streak += 1
                    current_num += 1
                streak = max(streak , current_streak)
        return streak        


                 




