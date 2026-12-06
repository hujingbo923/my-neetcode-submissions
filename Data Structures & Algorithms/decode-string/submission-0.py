class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        ins = 0
        outs = 0
        i = 1
        for c in s:
            stack.append(c)
            if stack and stack[-1] == "]":
                temp = ""
                stack.pop()
                while stack and stack[-1] != "[":
                    if "a" <= stack[-1] <= "z":
                        temp = stack.pop() + temp
                stack.pop()
                jishu = ""
                while stack and "0" <= stack[-1] <= "9":
                    jishu = stack.pop() + jishu
                stack.append(int(jishu) * temp)

        return "".join(stack)
