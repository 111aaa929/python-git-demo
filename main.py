# 中缀表达式转后缀表达式（调度场算法）
def infixToPostfix(s):
    precedence = {'+':1, '-':1, '*':2, '/':2}
    stack = []
    res = []
    for ch in s:
        if ch.isalpha() or ch.isdigit():
            res.append(ch)
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                res.append(stack.pop())
            stack.pop()
        else:
            while stack and stack[-1]!='(' and precedence[stack[-1]]>=precedence[ch]:
                res.append(stack.pop())
            stack.append(ch)
    while stack:
        res.append(stack.pop())
    return ''.join(res)

if __name__ == "__main__":
    exp = input("请输入中缀表达式：")
    print("后缀表达式：", infixToPostfix(exp))
