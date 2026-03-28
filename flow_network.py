#!/usr/bin/env python3
"""Max flow (Ford-Fulkerson with BFS/Edmonds-Karp) — zero-dep."""
from collections import defaultdict, deque

class FlowNetwork:
    def __init__(self):
        self.graph=defaultdict(lambda:defaultdict(int))
    def add_edge(self, u, v, cap):
        self.graph[u][v]+=cap
    def bfs(self, source, sink, parent):
        visited={source}; queue=deque([source])
        while queue:
            u=queue.popleft()
            for v in self.graph[u]:
                if v not in visited and self.graph[u][v]>0:
                    visited.add(v); parent[v]=u; queue.append(v)
                    if v==sink: return True
        return False
    def max_flow(self, source, sink):
        flow=0
        while True:
            parent={}
            if not self.bfs(source,sink,parent): break
            # Find min capacity along path
            path_flow=float('inf'); v=sink
            while v!=source:
                u=parent[v]; path_flow=min(path_flow,self.graph[u][v]); v=u
            # Update residual capacities
            v=sink
            while v!=source:
                u=parent[v]
                self.graph[u][v]-=path_flow; self.graph[v][u]+=path_flow; v=u
            flow+=path_flow
        return flow

if __name__=="__main__":
    fn=FlowNetwork()
    edges=[("S","A",10),("S","B",10),("A","B",2),("A","C",4),("A","D",8),("B","D",9),("C","T",10),("D","T",6)]
    for u,v,c in edges: fn.add_edge(u,v,c)
    mf=fn.max_flow("S","T")
    print(f"Max flow: {mf}")
    # Bipartite matching via max flow
    fn2=FlowNetwork()
    fn2.add_edge("S","L1",1); fn2.add_edge("S","L2",1); fn2.add_edge("S","L3",1)
    fn2.add_edge("L1","R1",1); fn2.add_edge("L1","R2",1)
    fn2.add_edge("L2","R2",1); fn2.add_edge("L2","R3",1)
    fn2.add_edge("L3","R3",1)
    fn2.add_edge("R1","T",1); fn2.add_edge("R2","T",1); fn2.add_edge("R3","T",1)
    print(f"Max matching: {fn2.max_flow('S','T')}")
