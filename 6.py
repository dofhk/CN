import heapq

g = {
 'A': {'B':1,'C':4},
 'B': {'A':1,'C':2,'D':5},
 'C': {'A':4,'B':2,'D':1},
 'D': {'B':5,'C':1}
}

def static_route(s,d):
    return {('A','D'):['A','B','C','D']}.get((s,d),"None")

def rip(g,s):
    d={n:float('inf') for n in g}; d[s]=0
    for _ in g:
        for u in g:
            for v,w in g[u].items():
                if d[u]+w<d[v]: d[v]=d[u]+w
    return d

def ospf(g,s):
    pq=[(0,s)]; d={n:float('inf') for n in g}; d[s]=0
    while pq:
        dist,u=heapq.heappop(pq)
        for v,w in g[u].items():
            if dist+w<d[v]:
                d[v]=dist+w; heapq.heappush(pq,(d[v],v))
    return d


print("Network:", g)

print("\nStatic Route A → D:")
print(static_route('A','D'))

print("\nRIP from A:")
print(rip(g,'A'))

print("\nOSPF from A:")
print(ospf(g,'A'))