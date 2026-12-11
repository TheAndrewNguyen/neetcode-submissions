class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: 
            return 0

        # could add all of them to a set and count up
        tracker = set() 

        # add all of them to the set 
        for num in nums: 
            tracker.add(num)

        result = 1
        for num in nums:
            current = num 
            if (current - 1) not in tracker:
                consecutive = 0
                while(current + consecutive in tracker): 
                    consecutive += 1
                result = max(consecutive, result)
        
        return result