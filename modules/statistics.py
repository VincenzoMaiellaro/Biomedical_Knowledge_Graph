"""
Module for generating Knowledge Graph statistics.

This module handles:
- Calculating final graph statistics
- Analyzing original sources
- Comparing original sources vs processed graph
- Saving statistics in JSON format
"""

import os
import json
import pandas as pd
import networkx as nx
import obonet
from lxml import etree
from .config import (
    DOID_OBO, DOID_CSV, MESH_XML, MESH_CSV,
    HETIONET_NODES_TSV, HETIONET_EDGES_SIF,
    UTILS_DIR, abs_utils_path
)


class GraphStatistics:
    """
    Class for generating graph statistics.
    """
    
    def __init__(self, graph):
        """
        Initializes with the graph to analyze.
        
        Args:
            graph (nx.MultiDiGraph): The NetworkX graph
        """
        self.G = graph
    
    def generate_statistics(self):
        """
        Generates detailed graph statistics by source.
        
        Returns:
            dict: Dictionary with all statistics
        """
        print("[INFO] Generating graph statistics...")
        
        # Counters for nodes by source
        node_stats = self._count_nodes_by_source()
        
        # Counters for edges by relationship type and source
        edge_stats, edge_by_source = self._count_edges()
        
        # Graph properties
        graph_props = self._calculate_graph_properties()
        
        statistics = {
            "timestamp": pd.Timestamp.now().isoformat(),
            "totals": {
                "total_nodes": self.G.number_of_nodes(),
                "total_edges": self.G.number_of_edges()
            },
            "nodes_by_source": node_stats,
            "edges_by_type": edge_stats,
            "edges_by_source": edge_by_source,
            "graph_properties": graph_props
        }
        
        return statistics
    
    def _count_nodes_by_source(self):
        """Counts nodes grouped by source."""
        node_stats = {}
        for node_id, node_data in self.G.nodes(data=True):
            source = node_data.get('source', 'Unknown')
            node_stats[source] = node_stats.get(source, 0) + 1
        return node_stats
    
    def _count_edges(self):
        """Counts edges by type and source."""
        edge_stats = {}
        edge_by_source = {}
        
        for source, target, edge_data in self.G.edges(data=True):
            # Statistics by relationship type
            edge_type = edge_data.get('type', 'unknown')
            edge_stats[edge_type] = edge_stats.get(edge_type, 0) + 1
            
            # Statistics by source (based on involved nodes)
            source_node_source = self.G.nodes[source].get('source', 'Unknown')
            target_node_source = self.G.nodes[target].get('source', 'Unknown')
            
            # Count edge for both involved sources
            for node_source in [source_node_source, target_node_source]:
                edge_by_source[node_source] = edge_by_source.get(node_source, 0) + 1
        
        return edge_stats, edge_by_source
    
    def _calculate_graph_properties(self):
        """Calculates structural graph properties."""
        return {
            "is_directed": self.G.is_directed(),
            "is_multigraph": self.G.is_multigraph(),
            "number_of_selfloops": nx.number_of_selfloops(self.G),
            "density": nx.density(self.G) if self.G.number_of_nodes() > 0 else 0
        }
    
    def save_to_json(self, statistics, filepath=None):
        """
        Saves statistics to a JSON file.
        
        Args:
            statistics (dict): Statistics to save
            filepath (str, optional): File path. Default: utils/graph_statistics.json
        """
        if filepath is None:
            filepath = abs_utils_path('graph_statistics.json')
        
        os.makedirs(UTILS_DIR, exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(statistics, f, indent=2, ensure_ascii=False)
        
        print(f"[INFO] Statistics saved to: {filepath}")
        self._print_statistics_summary(statistics)
    
    def _print_statistics_summary(self, statistics):
        """Prints a statistics summary."""
        print("\n=== GRAPH STATISTICS ===")
        print(f"Total nodes: {statistics['totals']['total_nodes']}")
        print(f"Total edges: {statistics['totals']['total_edges']}")
        print("\nNodes by source:")
        for source, count in statistics['nodes_by_source'].items():
            print(f"  {source}: {count}")
        print("\nEdges by type (top 10):")
        sorted_edges = sorted(statistics['edges_by_type'].items(), key=lambda x: x[1], reverse=True)
        for edge_type, count in sorted_edges[:10]:
            print(f"  {edge_type}: {count}")
        print("========================\n")


class OriginalSourcesAnalyzer:
    """
    Class for analyzing original sources before preprocessing.
    """
    
    def analyze(self):
        """
        Analyzes original sources to count nodes and edges.
        
        Returns:
            dict: Dictionary with original sources statistics
        """
        print("[INFO] Analyzing original sources statistics...")
        
        source_stats = {}
        
        # 1. DOID Analysis
        source_stats['DOID'] = self._analyze_doid()
        
        # 2. MeSH Analysis
        source_stats['MeSH'] = self._analyze_mesh()
        
        # 3. Hetionet Analysis
        source_stats['Hetionet'] = self._analyze_hetionet()
        
        # Calculate totals
        total_nodes = sum(stats['nodes'] for stats in source_stats.values())
        total_edges = sum(stats['edges'] for stats in source_stats.values())
        
        original_sources_stats = {
            "timestamp": pd.Timestamp.now().isoformat(),
            "description": "Statistics of original sources before preprocessing",
            "original_sources": source_stats,
            "totals": {
                "total_nodes": total_nodes,
                "total_edges": total_edges
            }
        }
        
        return original_sources_stats
    
    def _analyze_doid(self):
        """Analyzes Disease Ontology."""
        doid_count = 0
        if os.path.exists(DOID_OBO):
            try:
                graph = obonet.read_obo(DOID_OBO)
                doid_count = len(graph.nodes())
                print(f"  [INFO] DOID: {doid_count} terms in .obo file")
            except Exception as e:
                print(f"  [WARNING] Error reading DOID .obo: {e}")
                if os.path.exists(DOID_CSV):
                    df = pd.read_csv(DOID_CSV)
                    doid_count = len(df)
                    print(f"  [INFO] DOID fallback: {doid_count} terms from CSV")
        
        return {'nodes': doid_count, 'edges': 0}
    
    def _analyze_mesh(self):
        """Analyzes MeSH."""
        mesh_count = 0
        if os.path.exists(MESH_XML):
            try:
                tree = etree.parse(MESH_XML)
                root = tree.getroot()
                descriptors = root.findall('.//DescriptorRecord')
                mesh_count = len(descriptors)
                print(f"  [INFO] MeSH: {mesh_count} descriptors in .xml file")
            except Exception as e:
                print(f"  [WARNING] Error reading MeSH .xml: {e}")
                if os.path.exists(MESH_CSV):
                    df = pd.read_csv(MESH_CSV)
                    mesh_count = len(df)
                    print(f"  [INFO] MeSH fallback: {mesh_count} terms from CSV")
        
        return {'nodes': mesh_count, 'edges': 0}
    
    def _analyze_hetionet(self):
        """Analyzes Hetionet."""
        hetionet_nodes = 0
        hetionet_edges = 0
        
        if os.path.exists(HETIONET_NODES_TSV):
            try:
                df_nodes = pd.read_csv(HETIONET_NODES_TSV, sep='\t')
                hetionet_nodes = len(df_nodes)
                print(f"  [INFO] Hetionet: {hetionet_nodes} nodes in .tsv file")
            except Exception as e:
                print(f"  [WARNING] Error reading Hetionet nodes: {e}")
        
        if os.path.exists(HETIONET_EDGES_SIF):
            try:
                df_edges = pd.read_csv(HETIONET_EDGES_SIF, sep='\t', header=None)
                hetionet_edges = len(df_edges)
                print(f"  [INFO] Hetionet: {hetionet_edges} edges in .sif file")
            except Exception as e:
                print(f"  [WARNING] Error reading Hetionet edges: {e}")
        
        return {'nodes': hetionet_nodes, 'edges': hetionet_edges}
    
    def save_to_json(self, statistics, filepath=None):
        """
        Saves original sources statistics to a JSON file.
        
        Args:
            statistics (dict): Statistics to save
            filepath (str, optional): File path
        """
        if filepath is None:
            filepath = abs_utils_path('original_sources_statistics.json')
        
        os.makedirs(UTILS_DIR, exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(statistics, f, indent=2, ensure_ascii=False)
        
        print(f"[INFO] Original sources statistics saved to: {filepath}")
        self._print_summary(statistics)
    
    def _print_summary(self, statistics):
        """Prints a statistics summary."""
        print("\n=== ORIGINAL SOURCES STATISTICS ===")
        print(f"Total nodes: {statistics['totals']['total_nodes']}")
        print(f"Total edges: {statistics['totals']['total_edges']}")
        print("\nDetail by source:")
        for source, stats in statistics['original_sources'].items():
            print(f"  {source}: {stats['nodes']} nodes, {stats['edges']} edges")
        print("===================================\n")


def update_original_sources_with_processed_stats(processed_statistics):
    """
    Updates original_sources_statistics.json with processed graph statistics.
    
    Args:
        processed_statistics (dict): Processed graph statistics
    """
    stats_file = abs_utils_path('original_sources_statistics.json')
    
    if os.path.exists(stats_file):
        with open(stats_file, 'r', encoding='utf-8') as f:
            original_stats = json.load(f)
        
        # Calculate reductions
        nodes_reduction = original_stats['totals']['total_nodes'] - processed_statistics['totals']['total_nodes']
        edges_reduction = original_stats['totals']['total_edges'] - processed_statistics['totals']['total_edges']
        
        # Calculate compression ratios
        nodes_ratio = processed_statistics['totals']['total_nodes'] / original_stats['totals']['total_nodes'] if original_stats['totals']['total_nodes'] > 0 else 0
        edges_ratio = processed_statistics['totals']['total_edges'] / original_stats['totals']['total_edges'] if original_stats['totals']['total_edges'] > 0 else 0
        
        # Add processed graph statistics
        original_stats['processed_graph_totals'] = {
            "description": "Statistics of final graph after preprocessing and semantic integration",
            "total_nodes": processed_statistics['totals']['total_nodes'],
            "total_edges": processed_statistics['totals']['total_edges'],
            "nodes_reduction": nodes_reduction,
            "edges_reduction": edges_reduction,
            "compression_ratio": {
                "nodes": round(nodes_ratio, 4),
                "edges": round(edges_ratio, 4)
            }
        }
        
        # Save updated file
        with open(stats_file, 'w', encoding='utf-8') as f:
            json.dump(original_stats, f, indent=2, ensure_ascii=False)
        
        print(f"[INFO] Processed graph statistics added to: {stats_file}")
        print(f"[INFO] Nodes reduction: {nodes_reduction} ({nodes_ratio:.1%} kept)")
        print(f"[INFO] Edges reduction: {edges_reduction} ({edges_ratio:.1%} kept)")
    else:
        print(f"[WARNING] Original statistics file not found: {stats_file}")
