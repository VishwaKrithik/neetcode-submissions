class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        bra = set("[({")
        print(bra)

        for ch in s:
            if ch in bra:
                stack.append(ch)
            else:
                if stack and (ch == ")" and stack[-1] == "(" or ch == "}" and stack[-1] == "{" or ch == "]" and stack[-1] == "["):
                    stack.pop()
                else:
                    return False
        
        return stack == []