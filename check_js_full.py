code = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.bundle.js', encoding='utf-8').read()

stack = []
pairs = {')': '(', '}': '{', ']': '['}
in_str = False
str_char = ''
skip = False
line_no = 1

for i, ch in enumerate(code):
    if ch == '\n':
        line_no += 1
    if skip:
        skip = False
        continue
    if ch == '\\':
        skip = True
        continue
    if ch in ('"', "'", '`'):
        if not in_str:
            in_str = True
            str_char = ch
        elif str_char == ch:
            in_str = False
    elif not in_str:
        if ch in ('(', '{', '['):
            stack.append((ch, line_no))
        elif ch in (')', '}', ']'):
            if not stack:
                print(f"Unmatched closing {ch} at line {line_no}")
                break
            top, top_line = stack.pop()
            if top != pairs[ch]:
                print(f"Mismatched {top} (line {top_line}) with {ch} (line {line_no})")
                break

print("Remaining unmatched symbols across entire file:", len(stack))
if len(stack) == 0:
    print("SUCCESS: Perfectly balanced braces, brackets, and parentheses across entire file!")
