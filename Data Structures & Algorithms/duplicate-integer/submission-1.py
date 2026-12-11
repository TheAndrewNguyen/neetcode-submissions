class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # strategy: traverse through the list, use a set to keep track of elements
        # Time complexity O(n) 
        # Space complexity O(n) 

        tracker = set() 

        for num in nums: 
            if num in tracker: 
                return True

            tracker.add(num) 

        return False
        