import os
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

def print_maze_with_path(problem, result_node, algorithm_name="Maze", maze_label="Maze", output_dir="../results/"):
    maze_arr = np.array(problem.maze, dtype=float)
    display_grid = np.zeros_like(maze_arr)
    
    display_grid.fill(0)
    
    if problem.explored_coords:
        for r, c in problem.explored_coords:
            display_grid[r, c] = 2
            
    if result_node:
        path_coords = [node.state for node in result_node.path()]
        for r, c in path_coords: 
            display_grid[r, c] = 3
            
    display_grid[problem.initial[0], problem.initial[1]] = 4
    display_grid[problem.goal[0], problem.goal[1]] = 5

    display_grid[maze_arr == 1] = 1 

    cmap = ListedColormap(['white', 'black', 'lightblue', 'red', 'green', 'gold'])
    plt.figure(figsize=(10, 10))
    
    plt.imshow(display_grid, cmap=cmap, vmin=0, vmax=5)
    
    plt.title(f"{maze_label} - {algorithm_name} Algorithm", fontsize=16)
    plt.xticks([])
    plt.yticks([])

    safe_algo = algorithm_name.replace(" ", "_").replace("(", "").replace(")", "")
    safe_maze = maze_label.replace(".", "_")
    
    os.makedirs(output_dir, exist_ok=True)
    file_name = os.path.join(output_dir, f"{safe_maze}_{safe_algo}_Result.png")
    
    plt.savefig(file_name, bbox_inches='tight', dpi=300)
    print(f"    [SAVED] {file_name}")
    plt.close()


def parse_moving_ai_map(file_path, max_size=50):
    maze = []
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
            map_lines = lines[4:] 
            
            for r in range(min(max_size, len(map_lines))):
                row = []
                line_data = map_lines[r].strip()
                for c in range(min(max_size, len(line_data))):
                    if line_data[c] == '.': 
                        row.append(0)
                    else: 
                        row.append(1)
                maze.append(row)
        return maze
    except Exception as e:
        print(f"Map reading error: {e}")
        return None


def find_valid_start_goal(maze):
    start, goal = None, None
    for r in range(len(maze)):
        for c in range(len(maze[0])):
            if maze[r][c] == 0:
                if start is None: 
                    start = (r, c)
                goal = (r, c)
    return start, goal


def parse_txt_maze(file_path):
    try:
        maze_arr = np.loadtxt(file_path, dtype=int)
        return maze_arr.tolist()
    except Exception as e:
        print(f"TXT map reading error: {file_path} - {e}")
        return None