"""Round 5 (own code): write the input list of all graphs with n <= 7 vertices, up to isomorphism (1,253 graphs),
from networkx's graph atlas (Read & Wilson, An Atlas of Graphs). The only use of networkx in the repository.
Run from round-5/:  python3 code/make_atlas.py H3/atlas_le7.json"""
import sys, json
import networkx as nx
graphs = [{'n': g.number_of_nodes(), 'edges': [list(e) for e in g.edges()]} for g in nx.graph_atlas_g()]
json.dump({'source': 'networkx graph_atlas_g (all graphs, 0..7 vertices, up to isomorphism)', 'graphs': graphs},
          open(sys.argv[1], 'w'))
