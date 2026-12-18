class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        #start of game empty record
        #operations[i] is the ith operation you must apply to the record

        record = []
        n = len(operations)
        for x in operations:
            if x == "+":
                record.append(record[-1] + record[-2])
            elif x == "D":
                record.append(record[-1] * 2)
            elif x == "C":
                record.pop()
            else:
                record.append(int(x))

        finalsum = 0
        for x in record:
            finalsum += x

        return finalsum