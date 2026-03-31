from rdflib import Graph
import pandas as pd

# Load RDF file
g = Graph()
g.parse("final_smart_city.rdf")

nodes = set()
edges = []

for s, p, o in g:
    s = str(s)
    p = str(p)
    o = str(o)

    nodes.add(s)
    nodes.add(o)
    edges.append((s, p, o))

# Save nodes
nodes_df = pd.DataFrame(list(nodes), columns=["name"])
nodes_df.to_csv("nodes.csv", index=False)

# Save edges
edges_df = pd.DataFrame(edges, columns=["source", "relation", "target"])
edges_df.to_csv("edges.csv", index=False)

print("✅ RDF converted to CSV successfully")