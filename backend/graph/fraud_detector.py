import networkx as nx
from graph.graph_builder import rebuild_graph


def detect_cycles():

    try:

        G = rebuild_graph()

        cycles = list(
            nx.simple_cycles(G)
        )

        return {
            "cycle_found":
            len(cycles) > 0,

            "cycles":
            cycles
        }

    except Exception:

        return {
            "cycle_found": False,
            "cycles": []
        }