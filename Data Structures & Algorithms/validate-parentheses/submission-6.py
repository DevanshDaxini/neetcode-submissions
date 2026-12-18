class Solution:
    def isValid(self, s: str) -> bool:

        #you have a list of characters () {} []
        #this is a stack problem

        #you want to push the (, {, [

        #[]
        #push [
        #pop ]
        #if empty then return true, else false

        #([{}])
        #( [ {
        #check the last element that is pushed onto the stack it must match its 
        #counterpart, if not immediatly fail, this means no alteranating

        stack = []
        pairs = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        for i in s:
            if i == "(" or i == "{" or i == "[":
                stack.append(i)
            elif i == ")" or i == "}" or i == "]":
                if stack and stack[-1] == pairs[i]:
                    stack.pop()
                else:
                    return False
            
        return not stack
