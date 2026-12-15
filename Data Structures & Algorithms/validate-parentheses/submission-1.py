class Solution:
    def isValid(self, s: str) -> bool:
        
        stack =[]

        for val in s:
            if val == "[" or val == "{" or val == "(":
                stack.append(val)
            else:
                if len(stack)!=0 and  ((val == "}" and stack[-1]=="{") or (val == "]" and stack[-1]=="[") or (val == ")" and stack[-1]=="(")):
                    stack.pop()
                else:
                    return False
        
        return len(stack) ==0
