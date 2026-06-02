import networkx as nx

G = nx.DiGraph()


def add_transaction(sender, receiver, amount):

    G.add_node(sender)
    G.add_node(receiver)

    G.add_edge(
        sender,
        receiver,
        amount=amount
    )

    return G


def get_graph_data():

    nodes = [{"id": node} for node in G.nodes()]

    edges = [
        {
            "source": u,
            "target": v,
            "amount": data["amount"]
        }
        for u, v, data in G.edges(data=True)
    ]

    return {
        "nodes": nodes,
        "edges": edges
    }