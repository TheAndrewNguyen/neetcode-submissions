class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # strategy: one pointer on each side 
        # if if the value is less than target move front pointer to the right 
        # if the value is greater than target move back pointer to the left 
        front = 0
        back = len(numbers) - 1

        while front < back: 
            current = numbers[front] + numbers[back] 

            if current > target: 
                back -= 1
            elif current < target: 
                front += 1
            else: 
                return [front+1, back+1]
        
        return [-1, -1]
        