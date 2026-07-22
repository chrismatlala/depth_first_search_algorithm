def dfs(adj_matrix, start_node):
    """
    Implement depth-first search algorithm on an undirected graph.
    
    Args:
        adj_matrix: 2D list representing adjacency matrix of an undirected graph
        start_node: integer representing the starting node
    
    Returns:
        list of all nodes reachable from start_node in DFS order
    """
    n = len(adj_matrix)
    visited = [False] * n
    result = []
    stack = [start_node]
    
    while stack:
        # Pop the last element (LIFO)
        node = stack.pop()
        
        # If node hasn't been visited
        if not visited[node]:
            visited[node] = True
            result.append(node)
            
            # Add all unvisited neighbors to the stack
            # We iterate in reverse order to maintain natural order
            # (so that smaller nodes are processed first)
            for neighbor in range(n - 1, -1, -1):
                if adj_matrix[node][neighbor] == 1 and not visited[neighbor]:
                    stack.append(neighbor)
    
    return result