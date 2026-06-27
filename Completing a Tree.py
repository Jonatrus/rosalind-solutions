"""
Problem

Figure 2. A labeled tree with 6 vertices and 5 edges.

An undirected graph is connected if there is a path connecting any two nodes. A tree is a connected (undirected) graph containing no cycles; this definition forces the tree to have a branching structure organized around a central core of nodes, just like its living counterpart. See Figure 2.

We have already grown familiar with trees in “Mendel's First Law”, where we introduced the probability tree diagram to visualize the outcomes of a random variable.

In the creation of a phylogeny, taxa are encoded by the tree's leaves, or nodes having degree 1. A node of a tree having degree larger than 1 is called an internal node.

Given: A positive integer n (n ≤ 1000) and an adjacency list corresponding to a graph on n nodes that contains no cycles.

Return: The minimum number of edges that can be added to the graph to produce a tree.
"""

import networkx as nx

G = nx.Graph()

with open("data/rosalind_tree.txt") as f:
    n = int(next(f)) # Skip first line as first line is just number of nodes.
    for line in f:
        u, v = map(int, line.split())
        G.add_edge(u, v) # Add the edges

G.add_nodes_from(range(1, n + 1)) # Add the nodes. Plus one because we want to start from 1 not 0.

k = nx.number_connected_components(G) # Tells us exact number of trees / componenets
print(k-1) 







