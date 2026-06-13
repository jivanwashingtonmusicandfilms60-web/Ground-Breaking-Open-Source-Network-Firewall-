class Network:
    def __init__(self):
        self.nodes = []

    def add_node(self, name):
        self.nodes.append(name)

    def list_nodes(self):
        return self.nodes
