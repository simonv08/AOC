with open('day3.txt', 'r') as f:
    directions = f.read().strip()

visited = set()
x, y = 0, 0
visited.add((x, y))  

moves = {
    '^': (0, 1),   
    'v': (0, -1),  
    '>': (1, 0),   
    '<': (-1, 0)   
}

for direction in directions:
    DirectionX, DirectionY = moves[direction]
    x += DirectionX
    y += DirectionY
    visited.add((x, y))

print(f"{len(visited)}")
