import re

def code_analysis(code_lines):
    redundant = []
    dead = []
    strength = []

    defined_vars = {}
    used_vars = set()

    for line in code_lines:
        line = line.strip()
        if not line or '=' not in line:
            continue

        var, expr = [x.strip() for x in line.split('=', 1)]
        defined_vars[var] = expr

        used_vars.update(re.findall(r'\b[a-zA-Z_]\w*\b', expr))

        if re.fullmatch(r'[\d\s\+\-\*\/]+', expr):
            val = eval(expr)
            redundant.append(f"'{expr}' is a constant expression. Replace with {val}.")

        if re.search(r'\b\w+\s*\\s*1\b', expr) or re.search(r'\b1\s\\s\w+\b', expr):
            strength.append(f"'{expr}' can be simplified by removing *1.")
        if re.search(r'\b\w+\s*\+\s*0\b', expr) or re.search(r'\b0\s*\+\s*\w+\b', expr):
            strength.append(f"'{expr}' can be simplified by removing +0.")

    for var in defined_vars:
        if var not in used_vars:
            dead.append(f"'{var}' assigned but never used (dead code).")

    print("Code Analysis Results:\n")

    print("Redundant Computation:")
    if redundant:
        for item in redundant:
            print(f"   - {item}")
    else:
        print("   - None")

    print("\nDead Code:")
    if dead:
        for item in dead:
            print(f"   - {item}")
    else:
        print("   - None")

    print("\nStrength Reduction:")
    if strength:
        for item in strength:
            print(f"   - {item}")
    else:
        print("   - None")

code = [
    "x = 2 * 8",
    "y = x * 1",
    "z = y + 0"
]

code_analysis(code)