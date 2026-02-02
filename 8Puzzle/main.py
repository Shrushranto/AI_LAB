from bfs import bfs
from dfs import dfs
from astar import astar
from utils import print_state

def main():
    print("Enter the initial state (use 0 for blank)")
    print("Example: 1 2 3 4 5 6 7 0 8")

    start = tuple(map(int, input("Enter state: ").split()))

    print("Enter the GOAL state (use 0 for blank)")
    goal_state = tuple(map(int, input("Enter state: ").split()))

    print("\nChoose Algorithm:")
    print("1. BFS")
    print("2. DFS")
    print("3. A*")

    choice = input("Enter choice (1/2/3): ")

    print("\nInitial State:")
    print_state(start)

    if choice == "1":
        steps = bfs(start, goal_state)
        algo = "BFS"
    elif choice == "2":
        steps = dfs(start, goal_state)
        algo = "DFS"
    elif choice == "3":
        steps = astar(start, goal_state)
        algo = "A*"
    else:
        print("Invalid choice")
        return

    if steps != -1:
        print(f"{algo} found solution in {steps} steps.")
    else:
        print(f"{algo} could not find a solution.")


if __name__ == "__main__":
    main()
