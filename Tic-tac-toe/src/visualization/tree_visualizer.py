import os
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

class TreeVisualizer:
    def __init__(self):
        os.makedirs("results/visualizations", exist_ok=True)

    """-----------------------------
    Name: visualize
    Params: 
        tree_data - Tree data structure
        filename_prefix - Prefix for the output filename
    Desc: Visualize a decision tree
    ----------------------------------"""
    def visualize(self, tree_data, filename_prefix):
        if tree_data is None:
            print("No tree data available for visualization.")
            return

        
        G = nx.DiGraph()
        node_labels = {}
        node_colors = []
        # Creates directed graph

        
        self._build_graph(G, tree_data, "root", None, node_labels, node_colors)
        #build recursively graph

       
        pos = nx.spring_layout(G, seed=42)  
        #define layout

        
        plt.figure(figsize=(15, 10))
        nx.draw(
            G, pos, with_labels=True, labels=node_labels, 
            node_color=node_colors, cmap=plt.get_cmap("coolwarm"),
            node_size=1500, font_size=8, edge_color="gray"
        )
        # draw graph

        
        filename = f"results/visualizations/{filename_prefix}_tree.png"
        plt.savefig(filename)
        plt.close()
        print(f"Decision tree visualization saved as: {filename}")
        #save visualization


    """-----------------------------
    Name: _build_graph
    Params: 
        G - Graph object
        node_data - Tree node data
        node_id - Current node ID
        parent_id - Parent node ID
        node_labels - Dictionary for node labels
        node_colors - List for node colors
    Desc: Recursively builds the graph for visualization
    ----------------------------------"""
    def _build_graph(self, G, node_data, node_id, parent_id, node_labels, node_colors):
        G.add_node(node_id)
        node_labels[node_id] = node_id if node_id == "root" else f"{node_data.get('score', 'N/A')}"
        #adds node to graph

        #node color based on score
        if "pruned" in node_data and node_data["pruned"]:
            node_colors.append("red")  # Pruned branch (Alpha-Beta)
        elif "score" in node_data:
            score = node_data["score"]
            if score > 0:
                node_colors.append("lightgreen")
                #winning move
            elif score < 0:
                node_colors.append("lightblue")
                #losing move
            else:
                node_colors.append("lightyellow")
                #tie
        else:
            node_colors.append("white")
            #default

        
        if parent_id:
            G.add_edge(parent_id, node_id)
        #connect to parent

        
        if "children" in node_data:
            for move, child_data in node_data["children"].items():
                self._build_graph(G, child_data, move, node_id, node_labels, node_colors)
                #recursively build graph
