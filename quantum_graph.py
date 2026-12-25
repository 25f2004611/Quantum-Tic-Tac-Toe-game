import networkx as nx
import matplotlib.pyplot as plt

#create an empty graph
G=nx.Graph()

#Add 9 board cells as nodes
G.add_nodes_from(range(9))

#Add a quantum move between cells 2 and 7
G.add_edge(2,7)
G.add_edge(2,5)
G.add_edge(5,7)

# Detect cycles
cycles=nx.cycle_basis(G)

print("Detected Cycles:",cycles)

#Display graph
nx.draw(G,
        with_labels=True,
        node_color="lightblue",
        node_size=1000,
        font_size=12
        )
plt.show()

