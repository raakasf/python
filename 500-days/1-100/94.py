import networkx as nx

G = nx.DiGraph([(1, 2), (2, 3), (3, 1), (3, 4)])
pred = list(G.predecessors(3))
succ = list(G.successors(3))
print(pred, succ)
