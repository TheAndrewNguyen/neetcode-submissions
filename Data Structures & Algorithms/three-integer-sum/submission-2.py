class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # strategy: sort the list, anchor at all values < 0 (can't make 0 out of 3 positive numbers)
        # use two pointers to check the rest of the values to see if we can get a set to equal 0
        # time complexity: O(n^2)
        # space complexity: O(1), if result array doesn't count

        nums.sort() 
        result = [] 

        for index, value in enumerate(nums): 
            # check values up to 0
            if value > 0: 
                break
            
            # skip duplicates 
            if index > 0 and value == nums[index - 1]: 
                continue

            l = index + 1
            r = len(nums) - 1

            while l < r:
                current = value + nums[l] + nums[r] 

                if current == 0: 
                    result.append([value, nums[l], nums[r]]) 
                    r -= 1
                    l += 1

                    # move left pointers past duplicates
                    while l < r and nums[l] == nums[l - 1]: 
                        l += 1

                elif current > 0: 
                    r -= 1

                elif current < 0: 
                    l += 1

        return result