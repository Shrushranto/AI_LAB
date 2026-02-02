from collections import deque
from utils import get_neighbors


def bfs(start_state,goal_state):
    queue = deque([(start_state, 0)])
    visited = set([start_state])

    while queue:
        state, depth = queue.popleft()

        if state == goal_state:
            return depth

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, depth + 1))
    return -1
