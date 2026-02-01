with open('day3.txt', 'r') as f:
    directions = f.read().strip()

visited = set()
santa_x, santa_y = 0, 0
robo_x, robo_y = 0, 0
visited.add((santa_x, santa_y))  

moves = {
    '^': (0, 1),   
    'v': (0, -1),  
    '>': (1, 0),   
    '<': (-1, 0)   
}

for i, direction in enumerate(directions):
    dx, dy = moves[direction]
    
    if i % 2 == 0:  # Even index: Santa's turn
        santa_x += dx
        santa_y += dy
        visited.add((santa_x, santa_y))
    else:  # Odd index: Robo-Santa's turn
        robo_x += dx
        robo_y += dy
        visited.add((robo_x, robo_y))

print(f"{len(visited)}")
