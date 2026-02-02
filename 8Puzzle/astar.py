import heapq
from utils import get_neighbors


def heuristic(state, goal_state):
    distance = 0
    for i in range(9):
        if state[i] != 0:
            goal_index = goal_state.index(state[i])
            distance += abs(i // 3 - goal_index // 3) + abs(i % 3 - goal_index % 3)
    return distance


def astar(start_state, goal_state):
    pq = []
    heapq.heappush(pq, (heuristic(start_state), 0, start_state))
    visited = set()

    while pq:
        _, cost, state = heapq.heappop(pq)

        if state == goal_state:
            return cost

        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                g = cost + 1
                h = heuristic(neighbor)
                heapq.heappush(pq, (g + h, g, neighbor))

    return -1
