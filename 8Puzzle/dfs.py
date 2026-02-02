from utils import get_neighbors


def dfs(start_state,goal_state,max_depth=20):
    stack = [(start_state, 0)]
    visited = set()

    while stack:
        state, depth = stack.pop()

        if state == goal_state:
            return depth

        if depth < max_depth:
            visited.add(state)
            for neighbor in get_neighbors(state):
                if neighbor not in visited:
                    stack.append((neighbor, depth + 1))

    return -1
