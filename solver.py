# solver.py

import copy
from collections import deque
import heapq

from .state import GameState
from .get_next_states import get_next_states



def reconstruct_path(goal_state: GameState):
    path = []
    current = goal_state

    while current is not None:
        path.append(current)
        current = current.parent

    path.reverse()
    return path



def solve_bfs(initial_state: GameState):
    queue = deque()
    visited = set()

    root_key = initial_state.key()

    visited.add(root_key)
    queue.append(initial_state)

    while queue:
        state = queue.popleft()

        if state.is_goal():
            return {
                "found": True,
                "path": reconstruct_path(state),
                "visited_count": len(visited),
                "moves": state.moves
            }

        next_states = get_next_states(state)

        for child in next_states:
            child_key = child.key()

            if child_key not in visited:
                visited.add(child_key)

                child.parent = state

                queue.append(child)

    return {"found": False, "path": None, "visited_count": len(visited)}


def solve_dfs(initial_state: GameState, max_depth=50):
    stack = [(initial_state, 0)]
    visited = set()

    root_key = initial_state.key()
    visited.add(root_key)

    while stack:
        state, depth = stack.pop()

        if depth > max_depth:
            continue

        if state.is_goal():
            return {
                "found": True,
                "path": reconstruct_path(state),
                "visited_count": len(visited),
                "moves": state.moves
            }

        next_states = get_next_states(state)

        for child in next_states:
            child_key = child.key()

            if child_key not in visited:
                visited.add(child_key)
                child.parent = state

                stack.append((child, depth + 1))

    return {"found": False, "path": None, "visited_count": len(visited)}


def solve_ucs(initial_state: GameState):
    priority_queue = []
    visited = {}  
    counter = 0  
    root_key = initial_state.key()
    initial_state.g_cost = 0

    visited[root_key] = 0
    heapq.heappush(priority_queue, (0, counter, initial_state))
    counter += 1

    while priority_queue:
        current_cost, _, state = heapq.heappop(priority_queue)

        state_key = state.key()
        if state_key in visited and visited[state_key] < current_cost:
            continue

        if state.is_goal():
            return {
                "found": True,
                "path": reconstruct_path(state),
                "visited_count": len(visited),
                "moves": state.moves,
                "total_cost": current_cost
            }

        next_states = get_next_states(state)

        for child in next_states:
        
            move_cost = 1
            new_cost = current_cost + move_cost

            child_key = child.key()

            if child_key not in visited or new_cost < visited[child_key]:
                visited[child_key] = new_cost
                child.parent = state
                child.g_cost = new_cost

                heapq.heappush(priority_queue, (new_cost, counter, child))
                counter += 1

    return {"found": False, "path": None, "visited_count": len(visited), "total_cost": None}
