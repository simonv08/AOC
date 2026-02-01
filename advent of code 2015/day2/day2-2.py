with open('day2.txt') as f:
    total_ribbon = 0
    
    for line in f:
        line = line.strip()
        if not line:
            continue
        dimensions = sorted(map(int, line.split('x')))
        l, w, h = dimensions
        
        smallest_perimeter = 2 * (l + w)
        volume = l * w * h
        
        ribbon_needed = smallest_perimeter + volume
        total_ribbon += ribbon_needed
    
    print(f"Total ribbon needed: {total_ribbon} feet")
 