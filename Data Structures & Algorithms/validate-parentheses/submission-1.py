class Solution:
    def isValid(self, s: str) -> bool:
        # strategy loop through half of the array, 
        # then unstack and check if the opposite  is at the next index

        # edge case list is empty 
        if(len(s) == 0): 
            return True 

        stack = [] 

        closetoOpen = {")" : "(", "]" : "[", "}" : "{"}
        
        for c in s: 
            if c in closetoOpen: 
                if(len(stack) != 0 and stack.pop() == closetoOpen.get(c)): 
                    continue
                else: 
                    return False
            else: 
                stack.append(c)

        return len(stack) == 0
        