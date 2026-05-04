
from search import Problem

class MazeProblem(Problem):
    def __init__(self, initial, goal, maze):
        super().__init__(initial, goal)
        self.maze = maze
        self.rows = len(maze)
        self.cols = len(maze[0])
        self.nodes_expanded = 0
        self.explored_coords = set()

    def actions(self, state):
        self.nodes_expanded += 1
        self.explored_coords.add(state)
        
        possible_actions = []
        r, c = state

        if r > 0 and self.maze[r-1][c] == 0: possible_actions.append('UP')
        if r < self.rows - 1 and self.maze[r+1][c] == 0: possible_actions.append('DOWN')
        if c > 0 and self.maze[r][c-1] == 0: possible_actions.append('LEFT')
        if c < self.cols - 1 and self.maze[r][c+1] == 0: possible_actions.append('RIGHT')

        return possible_actions

    def result(self, state, action):
        r, c = state
        if action == 'UP': return (r-1, c)
        if action == 'DOWN': return (r+1, c)
        if action == 'LEFT': return (r, c-1)
        if action == 'RIGHT': return (r, c+1)