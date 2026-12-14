class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # use a stack as a tracker of the nums 
        # questions: Are the inputs confirmed to be valid or do we need to add guards? 
        # time complexity: O(n) looping through the array 
        # Space complexity: O(n), for the stack 

        tracker = []
        ops =  {"+", "C", "D"}
        for operation in operations: 
            # its an int
            if not operation in ops: 
                tracker.append(int(operation))
            else: 
                if operation == "+": 
                    first_score = tracker[-1]
                    second_score = tracker[-2]
                    tracker.append(first_score + second_score)
                elif operation == "D": 
                    double = tracker[-1] * 2
                    tracker.append(double)
                elif operation == "C": 
                    tracker.pop()

        # add up all the scores in the stack
        total = 0
        while len(tracker) != 0: 
            total += tracker.pop() 

        return total 
                

                