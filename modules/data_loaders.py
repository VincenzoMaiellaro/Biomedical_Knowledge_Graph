"""
Module for loading and mapping biomedical data sources.

This module handles:
- Loading data from Disease Ontology (DOID)
- Loading data from MeSH
- Loading data from Hetionet
- Creating mappings between equivalent entities
- Semantic alignment between different sources
"""

import os
import pandas as pd
from .config import (
    DOID_CSV, MESH_CSV, HETIONET_NODES_CSV, 
    HETIONET_NODES_TSV, CSV_DIR, abs_csv_path
)


def load_doid_synonyms():
    """
    Loads DOID mapping with synonyms.
    
    Returns:
        dict: Dictionary with key=name (lowercase) and value=dict with doid, name, synonyms
    """
    print("[INFO] Loading DOID mapping...")
    doid_map = {}
    
    if not os.path.exists(DOID_CSV):
        print(f"[WARN] File not found: {DOID_CSV}")
        return doid_map
    
    df = pd.read_csv(DOID_CSV)
    
    for _, row in df.iterrows():
        doid_info = {
            'doid': row['id'], 
            'name': row['name'], 
            'synonyms': str(row.get('synonyms', '')).split('|')
        }
        
        # Add main name
        doid_map[row['name'].lower()] = doid_info
        
        # Add synonyms
        for syn in str(row.get('synonyms', '')).split('|'):
            if syn and syn.strip():
                doid_map[syn.lower()] = doid_info
    
    print(f"[INFO] DOID mapping created: {len(doid_map)} names/synonyms")
    return doid_map


def load_mesh_terms():
    """
    Loads MeSH mapping.
    
    Returns:
        dict: Dictionary with key=name (lowercase) and value=dict with id, name
    """
    print("[INFO] Loading MeSH mapping...")
    mesh_map = {}
    
    if not os.path.exists(MESH_CSV):
        print(f"[WARN] File not found: {MESH_CSV}")
        return mesh_map
    
    df = pd.read_csv(MESH_CSV)
    
    for _, row in df.iterrows():
        mesh_map[row['Name'].lower()] = {
            'id': row['DescriptorUI'], 
            'name': row['Name']
        }
    
    print(f"[INFO] MeSH mapping created: {len(mesh_map)} terms")
    return mesh_map


def load_hetionet_names():
    """
    Loads real names from hetionet-nodes.tsv.
    
    Returns:
        dict: Dictionary with key=node id and value=node name
    """
    names_map = {}
    
    if os.path.exists(HETIONET_NODES_TSV):
        df = pd.read_csv(HETIONET_NODES_TSV, sep='\t')
        for _, row in df.iterrows():
            names_map[row['id']] = row['name']
    
    return names_map


def align_diseases(doid_map, mesh_map):
    """
    Creates alignment between DOID and MeSH based on names/synonyms.
    
    Args:
        doid_map (dict): DOID mapping
        mesh_map (dict): MeSH mapping
        
    Returns:
        pd.DataFrame: DataFrame with columns doid, mesh, name
    """
    print("[INFO] Aligning DOID-MeSH...")
    alignment = []
    
    for name, doid_info in doid_map.items():
        mesh_id = mesh_map.get(name)
        if mesh_id:
            alignment.append({
                'doid': doid_info['doid'], 
                'mesh': mesh_id['id'], 
                'name': name
            })
    
    print(f"[INFO] DOID-MeSH pairs found: {len(alignment)}")
    
    # Save alignment
    df_alignment = pd.DataFrame(alignment)
    os.makedirs(CSV_DIR, exist_ok=True)
    df_alignment.to_csv(abs_csv_path('disease_alignment.csv'), index=False)
    
    return df_alignment


def load_hetionet_nodes():
    """
    Loads Hetionet nodes from preprocessed CSV.
    
    Returns:
        pd.DataFrame: DataFrame with Hetionet nodes
    """
    if os.path.exists(HETIONET_NODES_CSV):
        return pd.read_csv(HETIONET_NODES_CSV)
    return pd.DataFrame()


def load_hetionet_edges():
    """
    Loads Hetionet edges from preprocessed CSV.
    
    Returns:
        pd.DataFrame: DataFrame with Hetionet edges
    """
    from .config import HETIONET_EDGES_CSV
    
    if os.path.exists(HETIONET_EDGES_CSV):
        return pd.read_csv(HETIONET_EDGES_CSV)
    return pd.DataFrame()
