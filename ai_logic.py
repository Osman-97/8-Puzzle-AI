import heapq
import random
import time

GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def h1_misplaced_tiles(state):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != GOAL_STATE[i])

def h2_manhattan_distance(state):
    distance = 0
    for i in range(9):
        if state[i] != 0:
            x1, y1 = i // 3, i % 3
            goal_index = GOAL_STATE.index(state[i])
            x2, y2 = goal_index // 3, goal_index % 3
            distance += abs(x1 - x2) + abs(y1 - y2)
    return distance

def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)
    row, col = zero_index // 3, zero_index % 3
    directions = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]
    
    for dr, dc, action in directions:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col
            new_state_list = list(state)
            new_state_list[zero_index], new_state_list[new_index] = new_state_list[new_index], new_state_list[zero_index]
            neighbors.append((tuple(new_state_list), action))
    return neighbors

def solve_puzzle_a_star(initial_state, heuristic_func):
    start_time = time.time()
    open_set = []
    heapq.heappush(open_set, (0, 0, initial_state, []))
    visited = set([initial_state])
    nodes_expanded = 0
    
    while open_set:
        f_score, g_score, current_state, path = heapq.heappop(open_set)
        
        if current_state == GOAL_STATE:
            return path, nodes_expanded, time.time() - start_time
            
        nodes_expanded += 1
        
        for neighbor, action in get_neighbors(current_state):
            if neighbor not in visited:
                visited.add(neighbor)
                new_g = g_score + 1
                new_h = heuristic_func(neighbor)
                new_f = new_g + new_h
                heapq.heappush(open_set, (new_f, new_g, neighbor, path + [action]))
                
    return None, nodes_expanded, time.time() - start_time

def is_solvable(state):
    inversions = 0
    state_list = [x for x in state if x != 0]
    for i in range(len(state_list)):
        for j in range(i + 1, len(state_list)):
            if state_list[i] > state_list[j]:
                inversions += 1
    return inversions % 2 == 0

def generate_random_state():
    tiles = list(range(9))
    random.shuffle(tiles)
    while not is_solvable(tuple(tiles)):
        random.shuffle(tiles)
    return tuple(tiles)

def is_adjacent_to_blank(state, index):
    zero_index = state.index(0)
    row1, col1 = index // 3, index % 3
    row2, col2 = zero_index // 3, zero_index % 3
    return abs(row1 - row2) + abs(col1 - col2) == 1

def swap_with_blank(state, index):
    state_list = list(state)
    zero_index = state.index(0)
    state_list[zero_index], state_list[index] = state_list[index], state_list[zero_index]
    return tuple(state_list)