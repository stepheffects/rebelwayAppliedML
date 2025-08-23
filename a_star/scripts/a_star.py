import heapq

class AStarPathFinding:
    def __init__(self, maze, start_pos, target_positions):
        self.maze = maze
        self.start_pos = start_pos
        self.target_positions = target_positions if isinstance(target_positions, list) else [target_positions]
        self.open_list = []
        self.closed_list = set()
        self.visted = {}

    def heuristic(self, pos, visited_targets):
        unvisited_targets = [target for target in self.target_positions if target not in visited_targets]
        if not unvisited_targets:
            return 0
        return min(abs(pos[0] - target[0]) + abs(pos[1] - target[1]) for target in unvisited_targets)
    
    def get_neighbors(self, pos):
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for d in directions:
            neighbor = (pos[0] + d[0], pos[1] + d[1])
            if self.is_valid(neighbor):
                neighbors.append(neighbor)
        return neighbors
    
    def is_valid(self, pos):
        row, col = pos
        return 0 <= row < len(self.maze) and 0 <= col < len(self.maze[0]) and self.maze[row][col] == 1
    
    def find_path(self):
        start_state = (self.start_pos, frozenset())
        heapq.heappush(self.open_list, (0, start_state))

        g_score = {start_state: 0}
        f_score = {start_state: self.heuristic(self.start_pos, set())}

        while self.open_list:
            _, current_state = heapq.heappop(self.open_list)
            current_pos, visited_targets = current_state
            
            if len(visited_targets) == len(self.target_positions):
                return self.reconstruct_path(current_state)
            
            self.closed_list.add(current_state)

            for neighbor in self.get_neighbors(current_pos):
                new_visited = set(visited_targets)
                if neighbor in self.target_positions:
                    new_visited.add(neighbor)
                
                neighbor_state = (neighbor, frozenset(new_visited))
                
                if neighbor_state in self.closed_list:
                    continue
                    
                tentative_g_score = g_score[current_state] + 1

                if neighbor_state not in g_score or tentative_g_score < g_score[neighbor_state]:
                    self.visted[neighbor_state] = current_state
                    g_score[neighbor_state] = tentative_g_score
                    f_score[neighbor_state] = g_score[neighbor_state] + self.heuristic(neighbor, new_visited)
                    heapq.heappush(self.open_list, (f_score[neighbor_state], neighbor_state))
        
        return None  
    
    def reconstruct_path(self, current_state):
        path = [current_state[0]]

        while current_state in self.visted:
            current_state = self.visted[current_state]
            path.append(current_state[0])

        path.reverse()
        return path

if __name__ == "__main__":
    maze = [
    [1, 1, 1, 0, 1, 1, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 1],
    [1, 1, 1, 1, 1, 0, 0, 1],
    [0, 1, 0, 0, 1, 1, 1, 1],
    [1, 1, 1, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1],
    [1, 1, 1, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 0, 1, 1, 1]
    ]

    start_pos = (0,0)
    target_positions = [(2, 4), (6, 5), (7, 7)]
    print(f"Start position: {start_pos}")
    print(f"Target positions: {target_positions}")

    path_finder = AStarPathFinding(maze, start_pos, target_positions)
    path = path_finder.find_path()

    if path:
        print(f"\nOptimal path visiting all targets: {path}")
        print(f"Path length: {len(path)} steps")
        print(f"Targets visited in order: {[pos for pos in path if pos in target_positions]}")
    else:
        print("No path found")