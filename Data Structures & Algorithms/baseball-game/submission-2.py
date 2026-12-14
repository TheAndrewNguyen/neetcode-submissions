class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # use a stack as a tracker of the nums 
        # questions: Are the inputs confirmed to be valid or do we need to add guards? 
        # time complexity: O(n) looping through the array 
        # Space complexity: O(n), for the stack 

        tracker = []
        ops =  {"+", "C", "D"}
        result = 0

        for operation in operations: 
            # its an int
            if not operation in ops: 
                tracker.append(int(operation))
                result += int(operation)
            else: 
                if operation == "+": 
                    first_score = tracker[-1]
                    second_score = tracker[-2]

                    plus_result = first_score + second_score
                    tracker.append(plus_result)
                    result += plus_result

                elif operation == "D": 
                    double = tracker[-1] * 2
                    tracker.append(double)
                    result += double

                elif operation == "C": 
                    c_operation = tracker.pop()
                    result -= c_operation

        return result 
                

                