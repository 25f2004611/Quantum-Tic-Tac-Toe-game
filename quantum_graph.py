import networkx as nx

def create_graph():
    G = nx.Graph()
    G.add_nodes_from(range(9))
    return G

def add_quantum_move(G, cell_a, cell_b):
    G.add_edge(cell_a, cell_b)

def detect_cycles(G):
    return nx.cycle_basis(G)