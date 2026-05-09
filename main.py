import matplotlib.pyplot as plt
from graph_builder import GraphBuilder
from visualizer import GraphVisualizer

builder = GraphBuilder()
for node in ["A", "B", "C", "D", "E"]:
    builder.add_vertex(node)

builder.add_edge("A", "B", 4)
builder.add_edge("A", "C", 2)
builder.add_edge("B", "C", 1)
builder.add_edge("B", "D", 5)
builder.add_edge("C", "D", 8)
builder.add_edge("C", "E", 10)
builder.add_edge("D", "E", 2)

graph = builder.get_graph()
visualizer = GraphVisualizer(graph)

plt.show()