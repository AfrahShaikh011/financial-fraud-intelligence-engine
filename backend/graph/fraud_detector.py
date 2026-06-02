import networkx as nx
from graph.graph_builder import G


def detect_cycles():

    try:
        cycles = list(nx.simple_cycles(G))

        return {
            "cycle_found": len(cycles) > 0,
            "cycles": cycles
        }

    except Exception:
        return {
            "cycle_found": False,
            "cycles": []
        }