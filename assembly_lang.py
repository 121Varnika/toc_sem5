import re

def tokenize(expr):
    token_re = re.compile(r'\s*(\d+\.\d+|\d+|[A-Za-z_]\w*|[()+\-*/])\s*')
    tokens = token_re.findall(expr)
    return tokens

def infix_to_postfix(tokens):
    prec = {'+':1, '-':1, '*':2, '/':2}
    output = []
    stack = []
    for tok in tokens:
        if re.fullmatch(r'\d+(\.\d+)?|[A-Za-z_]\w*', tok):  # number or identifier
            output.append(tok)
        elif tok in prec:
            while stack and stack[-1] != '(' and prec.get(stack[-1], 0) >= prec[tok]:
                output.append(stack.pop())
            stack.append(tok)
        elif tok == '(':
            stack.append(tok)
        elif tok == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if not stack or stack[-1] != '(':
                raise ValueError("Mismatched parentheses")
            stack.pop()
        else:
            raise ValueError(f"Unknown token: {tok}")
    while stack:
        if stack[-1] in ('(', ')'):
            raise ValueError("Mismatched parentheses")
        output.append(stack.pop())
    return output

def postfix_to_stack_code(postfix):
    op_map = {'+':'ADD', '-':'SUB', '*':'MUL', '/':'DIV'}
    asm = []
    for tok in postfix:
        if tok in op_map:
            asm.append(op_map[tok])
        else:
            asm.append(f'PUSH {tok}')
    return asm

def generate_stack_code(expr):
    tokens = tokenize(expr)
    postfix = infix_to_postfix(tokens)
    asm = postfix_to_stack_code(postfix)
    return asm

# Example usage:
if __name__ == "__main__":
    expr = "(a+b)*c"
    asm = generate_stack_code(expr)
    print("Input expression:", expr)
    print("Postfix:", ' '.join(infix_to_postfix(tokenize(expr))))
    print("\nGenerated stack-machine code:")
    for line in asm:
        print("  ", line)
