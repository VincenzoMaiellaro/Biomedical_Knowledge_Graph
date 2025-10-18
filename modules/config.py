"""
Configuration module for managing project paths and constants.

This module centralizes all paths related to input files, output files, and utilities,
facilitating project maintenance and organization.
"""

import os

# === Base project paths ===
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')
CSV_DIR = os.path.join(DATA_DIR, 'csv')
UTILS_DIR = os.path.join(PROJECT_ROOT, 'utils')


def abs_data_path(*parts):
    """
    Builds an absolute path in the data directory.
    
    Args:
        *parts: Path parts to concatenate
        
    Returns:
        str: Complete absolute path
    """
    return os.path.join(DATA_DIR, *parts)


def abs_csv_path(*parts):
    """
    Builds an absolute path in the csv directory.
    
    Args:
        *parts: Path parts to concatenate
        
    Returns:
        str: Complete absolute path
    """
    return os.path.join(CSV_DIR, *parts)


def abs_utils_path(*parts):
    """
    Builds an absolute path in the utils directory.
    
    Args:
        *parts: Path parts to concatenate
        
    Returns:
        str: Complete absolute path
    """
    return os.path.join(UTILS_DIR, *parts)


# === Input file paths (original sources) ===
DOID_OBO = abs_data_path('disease_ontology.obo')
MESH_XML = abs_data_path('mesh.xml')
HETIONET_EDGES_SIF = abs_data_path('hetionet-edges.sif')
HETIONET_NODES_TSV = abs_data_path('hetionet-nodes.tsv')

# === Processed CSV file paths ===
DOID_CSV = abs_csv_path('disease_ontology_clean.csv')
MESH_CSV = abs_csv_path('mesh_clean.csv')
HETIONET_EDGES_CSV = abs_csv_path('hetionet_edges_clean.csv')
HETIONET_NODES_CSV = abs_csv_path('hetionet_nodes_clean.csv')
DISEASE_ALIGNMENT_CSV = abs_csv_path('disease_alignment.csv')

# === Output file paths ===
GRAFO_NX = abs_data_path('knowledge_graph.gpickle')
GRAPH_STATS_JSON = abs_utils_path('graph_statistics.json')
ORIGINAL_SOURCES_STATS_JSON = abs_utils_path('original_sources_statistics.json')

# === Hetionet relationship type mapping ===
HETIONET_RELATION_MAP = {
    # Existing relationships maintained
    'CtD': 'treats',                           # Compound treats Disease
    'CdD': 'associated_with',                  # Compound associated with Disease  
    'DsS': 'has_symptom',                      # Disease has Symptom
    'DaG': 'associated_with_gene',             # Disease associated with Gene
    'DdG': 'associated_with_gene',             # Disease associated with Gene (downregulation)
    'DuG': 'associated_with_gene',             # Disease associated with Gene (upregulation)
    'DlA': 'belongs_to_category',              # Disease belongs to Anatomy
    'CbG': 'binds_to_gene',                    # Compound binds Gene
    'CrC': 'resembles',                        # Compound resembles Compound
    'CuG': 'upregulates_gene',                 # Compound upregulates Gene
    'CdG': 'downregulates_gene',               # Compound downregulates Gene
    'DpS': 'presents_with_symptom',            # Disease presents with Symptom
    'DrD': 'resembles_disease',                # Disease resembles Disease
    
    # Additional relationships added for completeness
    'GpBP': 'participates_in_biological_process',  # Gene participates in Biological Process
    'AeG': 'expresses_gene',                       # Anatomy expresses Gene
    'Gr>G': 'regulates_gene',                      # Gene regulates Gene
    'GiG': 'interacts_with_gene',                  # Gene interacts with Gene
    'CcSE': 'causes_side_effect',                  # Compound causes Side Effect
    'AdG': 'downregulates_gene',                   # Anatomy downregulates Gene
    'AuG': 'upregulates_gene',                     # Anatomy upregulates Gene
    'GpMF': 'participates_in_molecular_function',  # Gene participates in Molecular Function
    'GpPW': 'participates_in_pathway',             # Gene participates in Pathway
    'GpCC': 'participates_in_cellular_component',  # Gene participates in Cellular Component
    'GcG': 'covaries_with_gene',                   # Gene covaries with Gene
    'PCiC': 'includes_compound',                   # Pharmacologic Class includes Compound
    'CpD': 'palliates_disease',                   # Compound palliates Disease
    'metaedge': 'metadata_edge',                   # Metadata edge (header/descriptor)
}


def ensure_directories():
    """
    Creates necessary directories if they don't exist.
    """
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(CSV_DIR, exist_ok=True)
    os.makedirs(UTILS_DIR, exist_ok=True)
    print(f"[INFO] Directory verificate/create: {DATA_DIR}, {CSV_DIR}, {UTILS_DIR}")
