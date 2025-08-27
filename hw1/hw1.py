# NUMBER 1: BFS

def bfs(
    graph: dict, 
    start: str, 
    goal: str, 
    path: list = [], 
    queue: list = [], 
    visited: set = set()
):
    '''
    Apply BFS on graph starting from start node

    Args:
        graph (dict): dict representing the graph
        start (str): starting node
        goal (str): goal node
        path (list): path from start to goal
        queue (list): list keeping track of nodes to visit
        visited (set): set keeping track of already visited nodes
    '''
    queue.append(start) # make queue not empty
    while(queue):
        node = queue.pop(0) # dequeue the visiting node
        visited.add(node) # now, node is visited
        path.append(node) # every node visited in order before goal node is in path to it
        if node == goal: # checking here allows for goal to be in path
            print(path)
            return path # return path taken to get to this node
        if node in graph: # avoid KeyError with map due to incomplete graph representation
            for neighbor in graph[node]: # visit neighbors
                if (neighbor not in visited): # only add neighbor to queue if not visited
                    queue.append(neighbor) # add neighbor to those nodes to visit
    print("No path found!") # only hit if no path is found
    return []

# BFS assertion test case chosen: "A" -> "G"

graph = {"A":["B", "C"], "B":["D", "E"], "C":["F", "G"]}
assert(bfs(graph, "A", "G") == ["A", "B", "C", "D", "E", "F", "G"])

# NUMBER 2, PART 5: New algorithm

import math as m

def faster_search_algo(n):
    '''
    Generate a sequence of "Left" and "Right" steps needed to
    reach a goal node n.
    
    n (int): goal node
    '''
    # list which will contain sequence of "Left" and "Right"
    sequence = []
    # compute level at which node n is
    l = m.floor(m.log(n, 2))
    # (a)
    left = m.pow(2, l)
    right = 2 * left
    for i in range(l):
        midpoint = (left + right)/2
        if n < midpoint:
            # (b)
            sequence.append("Left")
            right = midpoint
        # (c)
        else:
            sequence.append("Right")
            left = midpoint
    return sequence

# check result

print(faster_search_algo(165))