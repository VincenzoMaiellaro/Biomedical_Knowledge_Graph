import os
import pandas as pd
import obonet
from lxml import etree

# Utility per path assoluto rispetto alla root del progetto
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, 'A_kg_builder', 'data')
CSV_DIR = os.path.join(DATA_DIR, 'csv')

def abs_data_path(*parts):
    return os.path.join(DATA_DIR, *parts)

def abs_csv_path(*parts):
    return os.path.join(CSV_DIR, *parts)

# Preprocessing Disease Ontology OBO
def preprocess_doid_obo():
    print("[INFO] Preprocessing Disease Ontology OBO...")
    path = abs_data_path('disease_ontology.obo')
    if not os.path.exists(path):
        print(f"[WARN] File non trovato: {path}")
        return None
    graph = obonet.read_obo(path)
    print(f"[INFO] OBO caricato: {len(graph.nodes)} nodi, {len(graph.edges)} archi")
    disease_list = [
        {'id': n, 'name': d.get('name') or n}
        for n, d in graph.nodes(data=True)
    ]
    df = pd.DataFrame(disease_list)
    os.makedirs(CSV_DIR, exist_ok=True)
    df.to_csv(abs_csv_path('disease_ontology_clean.csv'), index=False)
    print(f"[INFO] Preprocessing Disease Ontology completato. Malattie estratte: {len(df)}")
    return df

# Preprocessing Hetionet EDGES SIF
def preprocess_hetionet_edges():
    print("[INFO] Preprocessing Hetionet EDGES SIF...")
    path = abs_data_path('hetionet-edges.sif')
    if not os.path.exists(path):
        print(f"[WARN] File non trovato: {path}")
        return None
    edges = []
    with open(path) as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) == 3:
                edges.append(tuple(parts))
    df = pd.DataFrame(edges, columns=['source', 'type', 'target'])
    df = df.drop_duplicates()
    os.makedirs(CSV_DIR, exist_ok=True)
    df.to_csv(abs_csv_path('hetionet_edges_clean.csv'), index=False)
    print(f"[INFO] Preprocessing Hetionet EDGES completato. Relazioni estratte: {len(df)}")
    return df

# Preprocessing Hetionet Nodes TSV
def preprocess_hetionet_nodes():
    print("[INFO] Preprocessing Hetionet NODES TSV...")
    path = abs_data_path('hetionet-nodes.tsv')
    if not os.path.exists(path):
        print(f"[WARN] File non trovato: {path}")
        return None
    df = pd.read_csv(path, sep='\t')
    os.makedirs(CSV_DIR, exist_ok=True)
    df.to_csv(abs_csv_path('hetionet_nodes_clean.csv'), index=False)
    print(f"[INFO] Preprocessing Hetionet NODES completato. Nodi estratti: {len(df)}")
    return df

# Preprocessing MeSH XML
def preprocess_mesh_xml():
    print("[INFO] Preprocessing MeSH XML...")
    path = abs_data_path('mesh.xml')
    if not os.path.exists(path):
        print(f"[WARN] File non trovato: {path}")
        return None
    tree = etree.parse(path)
    root = tree.getroot()
    records = []
    for desc in root.findall('.//DescriptorRecord'):
        ui = desc.findtext('DescriptorUI')
        name = desc.findtext('DescriptorName/String') or ui
        records.append({'DescriptorUI': ui, 'Name': name})
    df = pd.DataFrame(records)
    os.makedirs(CSV_DIR, exist_ok=True)
    df.to_csv(abs_csv_path('mesh_clean.csv'), index=False)
    print(f"[INFO] Preprocessing MeSH XML completato. Termini estratti: {len(df)}")
    return df

def main():
    print("[INFO] Avvio preprocessing dati...")
    preprocess_doid_obo()
    preprocess_hetionet_edges()
    preprocess_hetionet_nodes()
    preprocess_mesh_xml()
    print("[INFO] Preprocessing completato.")

if __name__ == "__main__":
    main()
