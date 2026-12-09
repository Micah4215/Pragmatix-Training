#LC 20
def isValid(s):
    stack=[]
    for i in s:
        if i=='(' or i=='[' or i=='{':
            stack.append(i)
        else:
            if not stack:  #IS STACK EMPTY OR NOT
                return False
            elem=stack.pop()
            if(not((elem=='(' and i==')') or (elem=='[' and i==']') or (elem=='{' and i=='}'))):
                return False

    return len(stack) == 0

        