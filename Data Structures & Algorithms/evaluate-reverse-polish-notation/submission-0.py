class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:
            if token in {"*", "/", "-", "+"}:
                b = stack.pop()
                a = stack.pop()

                if token == "*":
                    value = a * b
                elif token == "/":
                    value = abs(a) // abs(b)
                    if (a < 0) != (b < 0):
                        value = -value
                elif token == "-":
                    value = a - b
                else:  # "+"
                    value = a + b

                stack.append(value)
            else:
                stack.append(int(token))

        return stack[-1]
