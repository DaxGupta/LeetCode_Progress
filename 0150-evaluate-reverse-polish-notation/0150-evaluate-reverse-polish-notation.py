class Solution:
    def resolve(self,a,b,operator)->int:
        if operator=="+":
            return a+b
        elif operator=="-":
            return a-b
        elif operator=="*":
            return a*b
        else:
            return int(a/b)

    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for token in tokens:
            if len(token)==1 and ord(token)<48:
                b=stack.pop()
                a=stack.pop()
                op=token
                res=self.resolve(a,b,op)
                stack.append(res)
            else:
                stack.append(int(token))
        return stack.pop()