from graph.graph_builder import add_transaction
from graph.fraud_detector import detect_cycles

add_transaction("A", "B", 1000)
add_transaction("B", "C", 2000)
add_transaction("C", "A", 3000)

result = detect_cycles()

print(result)