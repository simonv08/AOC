def is_nice(s):
    has_pair = False
    for i in range(len(s) - 1):
        pair = s[i:i+2]
        for j in range(i + 2, len(s) - 1):
            if s[j:j+2] == pair:
                has_pair = True
                break
        if has_pair:
            break
    
    if not has_pair:
        return False
    
    has_repeat_with_gap = False
    for i in range(len(s) - 2):
        if s[i] == s[i + 2]:
            has_repeat_with_gap = True
            break
    
    return has_repeat_with_gap

with open("day5.txt", "r") as f:
    strings = f.read().strip().split("\n")

nice_count = sum(1 for s in strings if is_nice(s))
print(f"Number of nice strings: {nice_count}")
