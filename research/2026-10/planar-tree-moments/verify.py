"""Compare grounded Laplacian and grove formulas with direct enumeration."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import networkx as nx
from sympy import Matrix


def verify(edges, arc):
    graph=nx.Graph(edges)
    u,v=arc[0],arc[-1]
    verts=[x for x in graph if x!=v]
    green=Matrix([[graph.degree(a) if a==b else -int(graph.has_edge(a,b))
                   for b in verts] for a in verts]).inv()

    def entry(a,b):
        return 0 if v in (a,b) else green[verts.index(a),verts.index(b)]

    predictions=0
    for a,b in zip(arc,arc[1:]):
        p=entry(u,a)-entry(u,b)
        resistance=entry(a,a)+entry(b,b)-2*entry(a,b)
        slack=entry(a,a)+entry(b,b)-entry(u,a)-entry(u,b)
        predictions+=p*(1-resistance+3*slack)
    marked=[frozenset(pair) for pair in zip(arc,arc[1:])]
    table=Counter()
    for subset in combinations(edges,len(graph)-1):
        tree=nx.Graph();tree.add_nodes_from(graph);tree.add_edges_from(subset)
        if not nx.is_tree(tree):continue
        path=nx.shortest_path(tree,u,v)
        used={frozenset(x) for x in zip(path,path[1:])}
        table[frozenset(i for i,e in enumerate(marked) if e in used)]+=1
    ntrees=sum(table.values())
    mean=Fraction(sum(len(s)*c for s,c in table.items()),ntrees)
    second=Fraction(sum(len(s)**2*c for s,c in table.items()),ntrees)
    assert mean==entry(u,u) and second-mean**2==predictions
    tested=0
    for k in range(1,len(marked)+1):
        for indices in combinations(range(len(marked)),k):
            starts=[u]+[arc[i+1] for i in indices]
            ends=[arc[i] for i in indices]+[v]
            groves=0
            for subset in combinations(edges,len(graph)-k-1):
                forest=nx.Graph();forest.add_nodes_from(graph);forest.add_edges_from(subset)
                parts=list(nx.connected_components(forest))
                if len(parts)!=k+1:continue
                blocks=[next(j for j,b in enumerate(parts) if a in b) for a in starts]
                groves+=int(len(set(blocks))==k+1 and all(t in parts[j] for t,j in zip(ends,blocks)))
            assert groves==sum(c for s,c in table.items() if set(indices)<=s)
            tested+=1
    return tested,ntrees


if __name__=="__main__":
    for n in range(3,7):
        rim=[(i,(i+1)%n) for i in range(n)]
        arc=list(range(n))
        for graph in (rim, rim+[(i,n) for i in range(n)]):
            print(n, verify(graph,arc))
