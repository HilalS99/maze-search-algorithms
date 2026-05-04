import os
import time

# Kendi yazdığımız modüllerden import ediyoruz
from search import breadth_first_graph_search, depth_first_graph_search, iterative_deepening_search
from algorithms import MazeProblem
from utils import print_maze_with_path, parse_moving_ai_map, find_valid_start_goal, parse_txt_maze

# =====================================================================
# PATH CONFIGURATION (Klasör Yolları)
# =====================================================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
KAGGLE_DIR = os.path.join(DATA_DIR, 'kaggle_mazes')
MOVING_AI_DIR = os.path.join(DATA_DIR, 'moving_ai')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')
os.makedirs(RESULTS_DIR, exist_ok=True)

# =====================================================================
# TEST RUNNER ENGINE
# =====================================================================
def run_and_evaluate(algorithm_name, algorithm_func, maze, start, goal, maze_label="Maze"):
    problem = MazeProblem(start, goal, maze)
    start_time = time.time()
    result_node = algorithm_func(problem)
    runtime = time.time() - start_time
    
    print(f"--- {maze_label} | {algorithm_name} ---")
    if result_node:
        print(f"Status: SUCCESS | Path: {len(result_node.solution())} steps | Nodes: {problem.nodes_expanded} | Time: {runtime:.6f} s")
        print_maze_with_path(problem, result_node, algorithm_name, maze_label, output_dir=RESULTS_DIR)
    else:
        print(f"Status: FAILED | Nodes: {problem.nodes_expanded}")
        print_maze_with_path(problem, None, algorithm_name, maze_label, output_dir=RESULTS_DIR)

# =====================================================================
# CUSTOM  MAZES
# =====================================================================
maze_easy = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

maze_medium = [
    [0, 1, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 1, 1, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 0],
    [0, 1, 1, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

maze_hard = [
    [0, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 1, 0, 1, 1, 0],
    [0, 0, 0, 1, 0, 0, 0, 1, 0, 0],
    [1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [0, 1, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 1, 1, 1, 0]
]

maze_impossible = [
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 1, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 1, 0, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 1],
    [0, 0, 0, 0, 1, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 1, 0, 1, 0],
    [0, 1, 0, 0, 1, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 1, 0, 1, 1, 1, 0]
]

maze_deep_narrow = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 1, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 0, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

maze_Direction_Bias = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 1],
    [0, 0, 0, 0, 1, 0, 0, 0, 0],
    [1, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1]
]


# =====================================================================
# MAIN EXECUTION 
# =====================================================================
if __name__ == "__main__":

    print("\n>>> TEST 1 Test of Scalibility<<<")
    run_and_evaluate("BFS", breadth_first_graph_search, maze_easy, (0, 0), (4, 4), "Maze_5x5")
    run_and_evaluate("DFS", depth_first_graph_search, maze_easy, (0, 0), (4, 4), "Maze_5x5")
    run_and_evaluate("IDFS", iterative_deepening_search, maze_easy, (0, 0), (4, 4), "Maze_5x5")

    run_and_evaluate("BFS", breadth_first_graph_search, maze_medium, (0, 0), (6, 7), "Maze_7x8")
    run_and_evaluate("DFS", depth_first_graph_search, maze_medium, (0, 0), (6, 7), "Maze_7x8")
    run_and_evaluate("IDFS", iterative_deepening_search, maze_medium, (0, 0), (6, 7), "Maze_7x8")

    run_and_evaluate("BFS", breadth_first_graph_search, maze_hard, (0, 0), (9, 9), "Maze_10x10")
    run_and_evaluate("DFS", depth_first_graph_search, maze_hard, (0, 0), (9, 9), "Maze_10x10")
    run_and_evaluate("IDFS", iterative_deepening_search, maze_hard, (0, 0), (9, 9), "Maze_10x10")

    print("\n>>> TEST 2 Test of Deep Narrow maze<<<")
    run_and_evaluate("BFS", breadth_first_graph_search, maze_deep_narrow, (0, 0), (2, 0), "Deep_Narrow")
    run_and_evaluate("DFS", depth_first_graph_search, maze_deep_narrow, (0, 0), (2, 0), "Deep_Narrow")

    print("\n>>> TEST 3 Test of Impossible maze<<<")
    run_and_evaluate("BFS", breadth_first_graph_search, maze_impossible, (0, 0), (9, 9), "Impossible_Goal")
    run_and_evaluate("DFS", depth_first_graph_search, maze_impossible, (0, 0), (9, 9), "Impossible_Goal")


    print("\n>>> TEST 4 Test of Direction Bias <<<")
    run_and_evaluate("BFS", breadth_first_graph_search, maze_Direction_Bias, (4, 0), (4, 8), "Direction_Bias")
    run_and_evaluate("DFS", depth_first_graph_search, maze_Direction_Bias, (4, 0), (4, 8), "Direction_Bias")

    print("\n>>> TEST 5 Test of Imperfect Maze  <<<")
    maze_28_file = os.path.join(KAGGLE_DIR, "maze1001_dim28.txt")
    if os.path.exists(maze_28_file):
        maze_28 = parse_txt_maze(maze_28_file)
        if maze_28:
            m_start, m_goal = find_valid_start_goal(maze_28)
            run_and_evaluate("BFS", breadth_first_graph_search, maze_28, m_start, m_goal, "Kaggle_28x28")
            run_and_evaluate("DFS", depth_first_graph_search, maze_28, m_start, m_goal, "Kaggle_28x28")
    else:
        print(f"[WARNING] File not found: {maze_28_file}")

    maze_52_file = os.path.join(KAGGLE_DIR, "maze0_dim52.txt")
    if os.path.exists(maze_52_file):
        maze_52 = parse_txt_maze(maze_52_file)
        if maze_52:
            m_start, m_goal = find_valid_start_goal(maze_52)
            run_and_evaluate("BFS", breadth_first_graph_search, maze_52, m_start, m_goal, "Kaggle_52x52")
            run_and_evaluate("DFS", depth_first_graph_search, maze_52, m_start, m_goal, "Kaggle_52x52")
    else:
        print(f"[WARNING] File not found: {maze_52_file}")

    print("\n>>> TEST 6 Test of Maze Topologies (KAGGLE 42x42) <<<")
    perfect_maze_file = os.path.join(KAGGLE_DIR, "perfect_maze0_dim42.txt")
    if os.path.exists(perfect_maze_file):
        maze_42_perf = parse_txt_maze(perfect_maze_file)
        p_start, p_goal = find_valid_start_goal(maze_42_perf)
        run_and_evaluate("BFS", breadth_first_graph_search, maze_42_perf, p_start, p_goal, "Perfect_42x42")
        run_and_evaluate("DFS", depth_first_graph_search, maze_42_perf, p_start, p_goal, "Perfect_42x42")
    
    imperfect_maze_file = os.path.join(KAGGLE_DIR, "imperfect_maze1168_dim42.txt")
    if os.path.exists(imperfect_maze_file):
        maze_42_imp = parse_txt_maze(imperfect_maze_file)
        i_start, i_goal = find_valid_start_goal(maze_42_imp)
        run_and_evaluate("BFS", breadth_first_graph_search, maze_42_imp, i_start, i_goal, "Imperfect_42x42")
        run_and_evaluate("DFS", depth_first_graph_search, maze_42_imp, i_start, i_goal, "Imperfect_42x42")


    print("\n>>> TEST 7 Test of Position of Goal <<<")
    maze_52_file = os.path.join(KAGGLE_DIR, "maze0_dim52.txt")
    if os.path.exists(maze_52_file):
        overhead_maze = parse_txt_maze(maze_52_file)
        if overhead_maze:
            run_and_evaluate("BFS (Near Target)", breadth_first_graph_search, overhead_maze, (1, 0), (1, 5), "maze")
            run_and_evaluate("DFS (Near Target)", depth_first_graph_search, overhead_maze, (1, 0), (1, 5), "maze")
            
            run_and_evaluate("BFS (Far Target)", breadth_first_graph_search, overhead_maze, (1, 0), (103, 104), "maze")
            run_and_evaluate("DFS (Far Target)", depth_first_graph_search, overhead_maze, (1, 0), (103, 104), "maze")


    print("\n>>> TEST 8 Test of Large Scale Environments (Moving AI 512x512)<<<")
    benchmark_file = os.path.join(MOVING_AI_DIR, "maze512-1-0.map")
    if os.path.exists(benchmark_file):
        benchmark_maze = parse_moving_ai_map(benchmark_file, max_size=512)
        if benchmark_maze:
            b_start, b_goal = find_valid_start_goal(benchmark_maze)
            print(f"[INFO] Massive Map '{benchmark_file}' loading... Get ready.")
            run_and_evaluate("BFS", breadth_first_graph_search, benchmark_maze, b_start, b_goal, "Benchmark_512x512")
            run_and_evaluate("DFS", depth_first_graph_search, benchmark_maze, b_start, b_goal, "Benchmark_512x512")
    else:
        print(f"[WARNING] Moving AI Benchmark file not found: {benchmark_file}")