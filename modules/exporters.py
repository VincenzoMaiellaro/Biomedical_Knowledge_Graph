"""
Module for exporting the Knowledge Graph in various formats.

This module handles:
- Exporting graph in pickle format (NetworkX)
- Exporting to other formats (RDF, Neo4j, etc.) - to be implemented
"""

import pickle
from .config import GRAFO_NX


class GraphExporter:
    """
    Class for exporting the graph in various formats.
    """
    
    def __init__(self, graph):
        """
        Initializes with the graph to export.
        
        Args:
            graph (nx.MultiDiGraph): The NetworkX graph
        """
        self.G = graph
    
    def export_to_pickle(self, filepath=None):
        """
        Exports the graph in pickle format (NetworkX serialization).
        
        Args:
            filepath (str, optional): Output file path. Default: data/knowledge_graph.gpickle
        """
        if filepath is None:
            filepath = GRAFO_NX
        
        print(f"[INFO] Exporting NetworkX graph to: {filepath}")
        
        with open(filepath, 'wb') as f:
            pickle.dump(self.G, f)
        
        print(f"[INFO] Graph exported successfully")
    
    def export_to_neo4j(self, uri, user, password):
        """
        Exports the graph to Neo4j.
        
        Args:
            uri (str): Neo4j database URI
            user (str): Username
            password (str): Password
            
        Note:
            Requires neo4j library installed.
            To be implemented based on requirements.
        """
        raise NotImplementedError("Neo4j export to be implemented")
    
    def export_to_rdf(self, filepath):
        """
        Exports the graph in RDF format.
        
        Args:
            filepath (str): Output file path
            
        Note:
            Requires rdflib library installed.
            To be implemented based on requirements.
        """
        raise NotImplementedError("RDF export to be implemented")
    
    def export_nodes_to_csv(self, filepath):
        """
        Exports graph nodes to CSV format.
        
        Args:
            filepath (str): Output file path
        """
        import pandas as pd
        
        nodes_data = []
        for node_id, node_attrs in self.G.nodes(data=True):
            node_data = {'id': node_id}
            node_data.update(node_attrs)
            nodes_data.append(node_data)
        
        df = pd.DataFrame(nodes_data)
        df.to_csv(filepath, index=False)
        print(f"[INFO] Nodes exported to: {filepath}")
    
    def export_edges_to_csv(self, filepath):
        """
        Exports graph edges to CSV format.
        
        Args:
            filepath (str): Output file path
        """
        import pandas as pd
        
        edges_data = []
        for source, target, edge_attrs in self.G.edges(data=True):
            edge_data = {'source': source, 'target': target}
            edge_data.update(edge_attrs)
            edges_data.append(edge_data)
        
        df = pd.DataFrame(edges_data)
        df.to_csv(filepath, index=False)
        print(f"[INFO] Edges exported to: {filepath}")


def export_networkx_graph(graph, filepath=None):
    """
    Exports the NetworkX graph in pickle format.
    
    Args:
        graph (nx.MultiDiGraph): The graph to export
        filepath (str, optional): Output file path
    """
    exporter = GraphExporter(graph)
    exporter.export_to_pickle(filepath)
