import networkx as nx

class GraphBuilder:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_vertex(self, vertex):
        if vertex:
            self.graph.add_node(vertex)

    def add_edge(self, start, end, weight=1):
        self.graph.add_edge(start, end, weight=weight)

    def delete_vertex(self, vertex):
        if vertex in self.graph:
            self.graph.remove_node(vertex)

    def delete_edge(self, start, end):
        if self.graph.has_edge(start, end):
            self.graph.remove_edge(start, end)

    def clear(self):
        self.graph.clear()

    def get_graph(self):
        return self.graph