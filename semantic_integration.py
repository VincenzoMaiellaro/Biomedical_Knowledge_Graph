"""
Main script for semantic integration and Knowledge Graph construction.

This script orchestrates the entire process of:
1. Analyzing original sources
2. Loading and mapping data sources (DOID, MeSH, Hetionet)
3. Semantic alignment between sources
4. Building the integrated NetworkX graph
5. Generating detailed statistics
6. Exporting the final graph

Usage:
    python 2_semantic_integration_refactored.py
"""

from modules.config import ensure_directories
from modules.data_loaders import (
    load_doid_synonyms,
    load_mesh_terms,
    align_diseases
)
from modules.graph_builder import build_knowledge_graph
from modules.statistics import (
    GraphStatistics,
    OriginalSourcesAnalyzer,
    update_original_sources_with_processed_stats
)
from modules.exporters import export_networkx_graph


def main():
    """
    Main function that orchestrates the entire semantic integration process.
    """
    print("="*60)
    print(" SEMANTIC INTEGRATION - BIOMEDICAL KNOWLEDGE GRAPH")
    print("="*60)
    print()
    
    # 0. Ensure necessary directories exist
    ensure_directories()
    
    # 1. Analyze original sources before preprocessing
    print("[STEP 1/6] Analyzing original sources...")
    original_analyzer = OriginalSourcesAnalyzer()
    original_sources_statistics = original_analyzer.analyze()
    original_analyzer.save_to_json(original_sources_statistics)
    
    # 2. Load data source mappings
    print("[STEP 2/6] Loading data source mappings...")
    doid_map = load_doid_synonyms()
    mesh_map = load_mesh_terms()
    
    # 3. Create alignment between DOID and MeSH
    print("[STEP 3/6] Semantic alignment DOID-MeSH...")
    alignment = align_diseases(doid_map, mesh_map)
    
    # 4. Build the integrated graph
    print("[STEP 4/6] Building Knowledge Graph...")
    G = build_knowledge_graph(doid_map, mesh_map)
    
    # 5. Generate and save final graph statistics
    print("[STEP 5/6] Generating statistics...")
    graph_stats = GraphStatistics(G)
    statistics = graph_stats.generate_statistics()
    graph_stats.save_to_json(statistics)
    
    # Update original statistics with processed graph data
    update_original_sources_with_processed_stats(statistics)
    
    # 6. Export the final graph
    print("[STEP 6/6] Exporting graph...")
    export_networkx_graph(G)
    
    print()
    print("="*60)
    print(" PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*60)
    print()
    print(f"📊 Final graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")
    print(f"📁 Graph saved to: data/knowledge_graph.gpickle")
    print(f"📈 Statistics saved to: utils/")
    print()


if __name__ == "__main__":
    main()
