import re

grid = [[0 for _ in range(1000)] for _ in range(1000)]

with open('day6.txt', 'r') as f:
    instructions = f.readlines()

for instruction in instructions:
    instruction = instruction.strip()
    
    match = re.match(r'(turn on|turn off|toggle) (\d+),(\d+) through (\d+),(\d+)', instruction)
    if match:
        action = match.group(1)
        x1, y1, x2, y2 = int(match.group(2)), int(match.group(3)), int(match.group(4)), int(match.group(5))
        
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                if action == 'turn on':
                    grid[x][y] += 1
                elif action == 'turn off':
                    grid[x][y] = max(0, grid[x][y] - 1)
                elif action == 'toggle':
                    grid[x][y] += 2

Total_light_level = sum(sum(row) for row in grid)

print(f"Total light level: {Total_light_level}")