def is_nice(s):
    vowels = "aeiou"
    vowel_count = sum(1 for char in s if char in vowels)
    if vowel_count < 3:
        return False
    
    has_double = False
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            has_double = True
            break
    if not has_double:
        return False
    
    forbidden = ["ab", "cd", "pq", "xy"]
    for substring in forbidden:
        if substring in s:
            return False
    
    return True

with open("day5.txt", "r") as f:
    strings = f.read().strip().split("\n")

nice_count = sum(1 for s in strings if is_nice(s))
print(f"Number of nice strings: {nice_count}")
