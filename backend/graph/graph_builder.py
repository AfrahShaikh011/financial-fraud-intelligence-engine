import networkx as nx
from database import get_db_connection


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


def rebuild_graph():

    G = nx.DiGraph()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT sender, receiver, amount
        FROM transactions
    """)

    rows = cursor.fetchall()

    conn.close()

    for sender, receiver, amount in rows:

        G.add_node(sender)
        G.add_node(receiver)

        G.add_edge(
            sender,
            receiver,
            amount=float(amount)
        )

    return G


def get_graph_data():

    G = rebuild_graph()

    nodes = [
        {"id": node}
        for node in G.nodes()
    ]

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