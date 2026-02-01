with open('day2.txt') as f:
    total_paper = 0
    count = 0
    
    for line in f:
        line = line.strip()
        if not line:
            continue
        count += 1
        dimensions = list(map(int, line.split('x')))
        l, w, h = dimensions
        
        surface_area = 2*l*w + 2*w*h + 2*h*l
        
        sides = [l*w, w*h, h*l]
        smallest_side = min(sides)
        
        paper_needed = surface_area + smallest_side
        total_paper += paper_needed
    
    print(f"Processed {count} presents")
    print(f"Total wrapping paper needed: {total_paper} square feet")
