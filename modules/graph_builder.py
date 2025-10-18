"""
Module for building the Knowledge Graph with NetworkX.

This module handles:
- Creating the MultiDiGraph
- Adding nodes from different sources (DOID, MeSH, Hetionet)
- Adding relationships/edges from Hetionet
- Tracking statistics during construction
"""

import networkx as nx
import pandas as pd
from .config import HETIONET_RELATION_MAP
from .data_loaders import load_hetionet_nodes, load_hetionet_edges


class GraphBuilder:
    """
    Class for building the biomedical Knowledge Graph.
    """
    
    def __init__(self):
        """Initializes the builder with an empty graph."""
        self.G = nx.MultiDiGraph()
        self.stats = {
            'nodes_added': 0,
            'edges_added': 0,
            'edges_skipped_no_mapping': 0,
            'edges_skipped_no_nodes': 0,
            'unknown_relation_types': set(),
            'missing_source_nodes': set(),
            'missing_target_nodes': set()
        }
    
    def add_doid_nodes(self, doid_map):
        """
        Adds nodes from Disease Ontology.
        
        Args:
            doid_map (dict): DOID mapping with node information
        """
        print("[INFO] Adding DOID nodes to graph...")
        
        # Remove duplicates (same DOID may appear with different names/synonyms)
        unique_doids = {}
        for name, info in doid_map.items():
            doid_id = info['doid']
            if doid_id not in unique_doids:
                unique_doids[doid_id] = info
        
        for i, (doid_id, info) in enumerate(unique_doids.items(), 1):
            self.G.add_node(
                doid_id,
                label='disease',
                name=info['name'],
                id=info['doid'],
                source='DOID',
                synonyms=info.get('synonyms', [])
            )
            self.stats['nodes_added'] += 1
            
            if i % 5000 == 0:
                print(f"  [PROGRESS] DOID nodes added: {i}/{len(unique_doids)}")
        
        print(f"[INFO] {len(unique_doids)} DOID nodes added")
    
    def add_hetionet_nodes(self):
        """
        Adds nodes from Hetionet (only if not already present).
        """
        print("[INFO] Adding Hetionet nodes to graph...")
        
        df_nodes = load_hetionet_nodes()
        
        if df_nodes.empty:
            print("[WARN] No Hetionet nodes to add")
            return
        
        added = 0
        for _, row in df_nodes.iterrows():
            if row['id'] not in self.G:
                self.G.add_node(
                    row['id'],
                    label=row['kind'].lower(),
                    name=row['name'],
                    id=row['id'],
                    source='Hetionet'
                )
                self.stats['nodes_added'] += 1
                added += 1
        
        print(f"[INFO] {added} Hetionet nodes added (out of {len(df_nodes)} total)")
    
    def add_mesh_nodes(self, mesh_map):
        """
        Adds nodes from MeSH (only if not already present in DOID or Hetionet).
        
        Args:
            mesh_map (dict): MeSH mapping with node information
        """
        print("[INFO] Adding MeSH nodes to graph...")
        
        # Remove duplicates
        unique_mesh = {}
        for name, info in mesh_map.items():
            mesh_id = info['id']
            if mesh_id not in unique_mesh:
                unique_mesh[mesh_id] = info
        
        added = 0
        for i, (mesh_id, info) in enumerate(unique_mesh.items(), 1):
            if mesh_id not in self.G:
                self.G.add_node(
                    mesh_id,
                    label='disease',
                    name=info['name'],
                    id=info['id'],
                    source='MeSH'
                )
                self.stats['nodes_added'] += 1
                added += 1
            
            if i % 5000 == 0:
                print(f"  [PROGRESS] MeSH nodes processed: {i}/{len(unique_mesh)}")
        
        print(f"[INFO] {added} MeSH nodes added (out of {len(unique_mesh)} total)")
    
    def add_hetionet_edges(self):
        """
        Adds edges from Hetionet using the relationship mapping.
        """
        print("[INFO] Adding Hetionet edges to graph...")
        
        df_edges = load_hetionet_edges()
        
        if df_edges.empty:
            print("[WARN] No Hetionet edges to add")
            return
        
        print(f"[DEBUG] Total edges to process: {len(df_edges)}")
        print(f"[DEBUG] Number of nodes in graph: {self.G.number_of_nodes()}")
        
        for i, row in enumerate(df_edges.itertuples(index=False), 1):
            rel_type = HETIONET_RELATION_MAP.get(row.type)
            
            if not rel_type:
                self.stats['edges_skipped_no_mapping'] += 1
                self.stats['unknown_relation_types'].add(row.type)
                continue
            
            if row.source in self.G and row.target in self.G:
                self.G.add_edge(row.source, row.target, type=rel_type)
                self.stats['edges_added'] += 1
            else:
                self.stats['edges_skipped_no_nodes'] += 1
                if row.source not in self.G:
                    self.stats['missing_source_nodes'].add(row.source)
                if row.target not in self.G:
                    self.stats['missing_target_nodes'].add(row.target)
            
            if i % 50000 == 0:
                print(f"  [PROGRESS] Edges processed: {i}/{len(df_edges)} - Added: {self.stats['edges_added']}")
        
        self._print_build_statistics()
    
    def _print_build_statistics(self):
        """Prints graph construction statistics."""
        print(f"\n=== GRAPH CONSTRUCTION STATISTICS ===")
        print(f"Nodes added: {self.stats['nodes_added']}")
        print(f"Edges added: {self.stats['edges_added']}")
        print(f"Edges skipped (unknown relation): {self.stats['edges_skipped_no_mapping']}")
        print(f"Edges skipped (missing nodes): {self.stats['edges_skipped_no_nodes']}")
        
        if self.stats['missing_source_nodes']:
            print(f"Missing source nodes (first 10): {list(self.stats['missing_source_nodes'])[:10]}")
        if self.stats['missing_target_nodes']:
            print(f"Missing target nodes (first 10): {list(self.stats['missing_target_nodes'])[:10]}")
        if self.stats['unknown_relation_types']:
            print(f"Unknown relation types: {self.stats['unknown_relation_types']}")
        
        print("=====================================\n")
    
    def get_graph(self):
        """
        Returns the constructed graph.
        
        Returns:
            nx.MultiDiGraph: The NetworkX graph
        """
        return self.G


def build_knowledge_graph(doid_map, mesh_map):
    """
    Builds the complete knowledge graph by integrating all sources.
    
    Args:
        doid_map (dict): DOID mapping
        mesh_map (dict): MeSH mapping
        
    Returns:
        nx.MultiDiGraph: The constructed NetworkX graph
    """
    print("[INFO] Building NetworkX graph...")
    
    builder = GraphBuilder()
    
    # 1. Add disease nodes (DOID)
    builder.add_doid_nodes(doid_map)
    
    # 2. Add Hetionet nodes (genes, compounds, etc.)
    builder.add_hetionet_nodes()
    
    # 3. Add MeSH nodes (only if not already present)
    builder.add_mesh_nodes(mesh_map)
    
    # 4. Add Hetionet relationships
    builder.add_hetionet_edges()
    
    G = builder.get_graph()
    print(f"[INFO] Graph created: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    
    return G
