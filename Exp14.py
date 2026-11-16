class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
            return True
        return False


def prim(graph, n):
    selected = [False] * n
    selected[0] = True
    print("Edges in Minimum Spanning Tree:")
    total_cost = 0
    edge_count = 0

    while edge_count < n - 1:
        min_val = float('inf')
        u = -1
        v = -1
        for i in range(n):
            if selected[i]:
                for j in range(n):
                    if not selected[j] and graph[i][j] != 0:
                        if graph[i][j] < min_val:
                            min_val = graph[i][j]
                            u = i
                            v = j
        if u != -1 and v != -1:
            selected[v] = True
            print(f"{u} - {v} : {min_val}")
            total_cost += min_val
            edge_count += 1
        else:
            break
            
    print(f"Total Minimum Cost: {total_cost}")


def kruskal(graph, n):
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if graph[i][j] != 0:
                edges.append((graph[i][j], i, j))

    # Sort edges in ascending order of weight
    edges.sort()

    ds = DisjointSet(n)
    total_cost = 0
    edge_count = 0

    for weight, u, v in edges:
        if ds.union(u, v):
            print(f"{u} - {v} : {weight}")
            total_cost += weight
            edge_count += 1
            if edge_count == n - 1:
                break
                
    print(f"Minimum Cost: {total_cost}")


# Driver code with the specified graph and test cases
if __name__ == "__main__":
    n = 5
    graph = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0]
    ]

    print("--- Prim's Algorithm ---")
    prim(graph, n)
    
    print("\n--- Kruskal’s Algorithm ---")
    kruskal(graph, n)
