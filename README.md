# FDSML 2024/25 - Biomedical Knowledge Graph
# FDSML 2024/25 - Knowledge Graph Biomedico

> 🇮🇹 **[Versione Italiana](#-versione-italiana)** | 🇬🇧 **[English Version](#-english-version)**

---

## 🇮🇹 Versione Italiana

Questo progetto implementa la costruzione e l'integrazione semantica di un knowledge graph biomedico completo, combinando tre fonti strutturate: **Hetionet**, **Disease Ontology (DOID)** e **MeSH**.

### 📊 Risultati Ottenuti

Il knowledge graph finale contiene:
- **89.857 nodi totali**
  - 47.031 nodi da Hetionet (geni, composti, anatomia, sintomi, pathway, etc.)
  - 11.870 nodi da Disease Ontology (malattie e termini correlati)
  - 30.956 nodi da MeSH (descrittori medici)
- **2.250.197 relazioni biomediche** di 20 tipi diversi

#### Tipi di Relazioni Integrate
- Relazioni gene-gene: `interacts_with_gene`, `regulates_gene`, `covaries_with_gene`
- Relazioni compound-gene: `binds_to_gene`, `downregulates_gene`, `upregulates_gene`
- Relazioni malattia-gene: `associated_with_gene`
- Relazioni malattia-sintomo: `presents_with_symptom`, `has_symptom`
- Relazioni compound-malattia: `treats`, `palliates_disease`, `associated_with`
- Relazioni gene-pathway/processo: `participates_in_biological_process`, `participates_in_molecular_function`, `participates_in_cellular_component`, `participates_in_pathway`
- Altre relazioni: `expresses_gene`, `causes_side_effect`, `resembles`, `resembles_disease`, `belongs_to_category`, `includes_compound`

### 🚀 Pipeline di Esecuzione

#### 1. Preprocessing dei Dati (`1_preprocess_data.py`)
Estrae e pulisce i dati dalle fonti originali:
- **Disease Ontology**: parsing del file `.obo` per estrarre malattie e sinonimi
- **Hetionet**: parsing di `hetionet-nodes.tsv` (nodi) e `hetionet-edges.sif` (relazioni)
- **MeSH**: parsing del file `.xml` per estrarre descrittori medici

**Output**: File CSV puliti nella directory `data/csv/`

#### 2. Integrazione Semantica (`2_semantic_integration.py`)
Integra le tre fonti in un unico grafo NetworkX:
- Crea mapping tra entità equivalenti (DOID ↔ MeSH)
- Costruisce un grafo MultiDiGraph con NetworkX
- Aggiunge nodi e relazioni mantenendo la provenienza di ciascuna entità
- Genera statistiche dettagliate del grafo finale

**Output**: 
- `data/knowledge_graph.gpickle`: grafo NetworkX serializzato
- `utils/graph_statistics.json`: statistiche complete del grafo
- `utils/original_sources_statistics.json`: confronto fonti originali vs grafo processato

### 📁 Struttura del Progetto

```
FDSML2024_25_Biomedical_Knowledge_Graph/
│
├── 1_preprocess_data.py           # Script per preprocessing dei dati
├── 2_semantic_integration.py      # Script per integrazione semantica
├── requirements.txt                # Dipendenze Python
├── README.md                       # Documentazione
│
├── data/                           # Directory dati
│   ├── knowledge_graph.gpickle    # Grafo finale NetworkX
│   ├── disease_ontology.obo       # [INPUT] Disease Ontology
│   ├── mesh.xml                   # [INPUT] MeSH XML
│   ├── hetionet-nodes.tsv         # [INPUT] Nodi Hetionet
│   ├── hetionet-edges.sif         # [INPUT] Relazioni Hetionet
│   └── csv/                       # CSV processati
│       ├── disease_ontology_clean.csv
│       ├── mesh_clean.csv
│       ├── hetionet_nodes_clean.csv
│       ├── hetionet_edges_clean.csv
│       └── disease_alignment.csv
│
└── utils/                          # Statistiche e report
    ├── graph_statistics.json      # Statistiche grafo integrato
    └── original_sources_statistics.json  # Statistiche fonti originali
```

### 🔧 Installazione e Utilizzo

#### Prerequisiti
- Python 3.8+
- Pip package manager

#### Installazione dipendenze
```bash
pip install -r requirements.txt
```

#### Esecuzione
```bash
# 1. Preprocessing dei dati
python 1_preprocess_data.py

# 2. Integrazione semantica e costruzione del grafo
python 2_semantic_integration.py
```

### 📦 Dipendenze Principali

- `pandas`: manipolazione dati tabulari
- `networkx`: costruzione e analisi grafi
- `obonet`: parsing file OBO (Disease Ontology)
- `lxml`: parsing file XML (MeSH)
- `numpy`, `scikit-learn`: calcoli scientifici e machine learning
- `matplotlib`, `plotly`: visualizzazione dati
- `sentence-transformers`, `transformers`: NLP e embeddings (per estensioni future)

### 📚 Fonti Dati

- **Hetionet**: https://het.io/ - Grafo biomedico eterogeneo con 47.031 nodi e oltre 2.2M relazioni
- **Disease Ontology**: https://disease-ontology.org/ - Ontologia strutturata di 11.870 malattie
- **MeSH**: https://www.nlm.nih.gov/mesh/meshhome.html - Thesaurus medico con 30.956 descrittori

### 📈 Proprietà del Grafo

- **Tipo**: MultiDiGraph (grafo diretto con archi multipli)
- **Densità**: 0.00028 (grafo sparso)
- **Self-loops**: 0
- **Formato**: NetworkX serializzato con pickle (`knowledge_graph.gpickle`)

### 🎯 Utilizzo del Grafo

Il grafo può essere caricato e utilizzato con NetworkX:

```python
import networkx as nx
import pickle

# Carica il grafo
with open('data/knowledge_graph.gpickle', 'rb') as f:
    G = pickle.load(f)

# Esplora i nodi
print(f"Numero di nodi: {G.number_of_nodes()}")
print(f"Numero di archi: {G.number_of_edges()}")

# Accedi agli attributi dei nodi
node_data = G.nodes['DOID:0001816']
print(f"Nome: {node_data['name']}")
print(f"Fonte: {node_data['source']}")

# Trova relazioni
for source, target, edge_data in G.edges(data=True):
    print(f"{source} --[{edge_data['type']}]--> {target}")
```

### 🔮 Sviluppi Futuri

- Integrazione con altre fonti biomediche (UniProt, DrugBank, etc.)
- Implementazione di algoritmi di link prediction
- Analisi di community e clustering
- Export verso Neo4j o altre graph databases
- Integrazione con pipeline di text mining per arricchimento dinamico
- Visualizzazione interattiva del grafo

### 📄 Licenza

Progetto accademico - FDSML 2024/25

---

## 🇬🇧 English Version

This project implements the construction and semantic integration of a comprehensive biomedical knowledge graph, combining three structured sources: **Hetionet**, **Disease Ontology (DOID)**, and **MeSH**.

### 📊 Results Achieved

The final knowledge graph contains:
- **89,857 total nodes**
  - 47,031 nodes from Hetionet (genes, compounds, anatomy, symptoms, pathways, etc.)
  - 11,870 nodes from Disease Ontology (diseases and related terms)
  - 30,956 nodes from MeSH (medical descriptors)
- **2,250,197 biomedical relationships** of 20 different types

#### Integrated Relationship Types
- Gene-gene relationships: `interacts_with_gene`, `regulates_gene`, `covaries_with_gene`
- Compound-gene relationships: `binds_to_gene`, `downregulates_gene`, `upregulates_gene`
- Disease-gene relationships: `associated_with_gene`
- Disease-symptom relationships: `presents_with_symptom`, `has_symptom`
- Compound-disease relationships: `treats`, `palliates_disease`, `associated_with`
- Gene-pathway/process relationships: `participates_in_biological_process`, `participates_in_molecular_function`, `participates_in_cellular_component`, `participates_in_pathway`
- Other relationships: `expresses_gene`, `causes_side_effect`, `resembles`, `resembles_disease`, `belongs_to_category`, `includes_compound`

### 🚀 Execution Pipeline

#### 1. Data Preprocessing (`1_preprocess_data.py`)
Extracts and cleans data from original sources:
- **Disease Ontology**: parsing `.obo` file to extract diseases and synonyms
- **Hetionet**: parsing `hetionet-nodes.tsv` (nodes) and `hetionet-edges.sif` (relationships)
- **MeSH**: parsing `.xml` file to extract medical descriptors

**Output**: Clean CSV files in the `data/csv/` directory

#### 2. Semantic Integration (`2_semantic_integration.py`)
Integrates the three sources into a single NetworkX graph:
- Creates mappings between equivalent entities (DOID ↔ MeSH)
- Builds a MultiDiGraph with NetworkX
- Adds nodes and relationships while maintaining the provenance of each entity
- Generates detailed statistics of the final graph

**Output**: 
- `data/knowledge_graph.gpickle`: serialized NetworkX graph
- `utils/graph_statistics.json`: complete graph statistics
- `utils/original_sources_statistics.json`: comparison of original sources vs processed graph

### 📁 Project Structure

```
FDSML2024_25_Biomedical_Knowledge_Graph/
│
├── 1_preprocess_data.py           # Data preprocessing script
├── 2_semantic_integration.py      # Semantic integration script
├── requirements.txt                # Python dependencies
├── README.md                       # Documentation
│
├── data/                           # Data directory
│   ├── knowledge_graph.gpickle    # Final NetworkX graph
│   ├── disease_ontology.obo       # [INPUT] Disease Ontology
│   ├── mesh.xml                   # [INPUT] MeSH XML
│   ├── hetionet-nodes.tsv         # [INPUT] Hetionet Nodes
│   ├── hetionet-edges.sif         # [INPUT] Hetionet Relationships
│   └── csv/                       # Processed CSVs
│       ├── disease_ontology_clean.csv
│       ├── mesh_clean.csv
│       ├── hetionet_nodes_clean.csv
│       ├── hetionet_edges_clean.csv
│       └── disease_alignment.csv
│
└── utils/                          # Statistics and reports
    ├── graph_statistics.json      # Integrated graph statistics
    └── original_sources_statistics.json  # Original sources statistics
```

### 🔧 Installation and Usage

#### Prerequisites
- Python 3.8+
- Pip package manager

#### Install dependencies
```bash
pip install -r requirements.txt
```

#### Execution
```bash
# 1. Data preprocessing
python 1_preprocess_data.py

# 2. Semantic integration and graph construction
python 2_semantic_integration.py
```

### 📦 Main Dependencies

- `pandas`: tabular data manipulation
- `networkx`: graph construction and analysis
- `obonet`: OBO file parsing (Disease Ontology)
- `lxml`: XML file parsing (MeSH)
- `numpy`, `scikit-learn`: scientific computing and machine learning
- `matplotlib`, `plotly`: data visualization
- `sentence-transformers`, `transformers`: NLP and embeddings (for future extensions)

### 📚 Data Sources

- **Hetionet**: https://het.io/ - Heterogeneous biomedical graph with 47,031 nodes and over 2.2M relationships
- **Disease Ontology**: https://disease-ontology.org/ - Structured ontology of 11,870 diseases
- **MeSH**: https://www.nlm.nih.gov/mesh/meshhome.html - Medical thesaurus with 30,956 descriptors

### 📈 Graph Properties

- **Type**: MultiDiGraph (directed graph with multiple edges)
- **Density**: 0.00028 (sparse graph)
- **Self-loops**: 0
- **Format**: NetworkX serialized with pickle (`knowledge_graph.gpickle`)

### 🎯 Graph Usage

The graph can be loaded and used with NetworkX:

```python
import networkx as nx
import pickle

# Load the graph
with open('data/knowledge_graph.gpickle', 'rb') as f:
    G = pickle.load(f)

# Explore nodes
print(f"Number of nodes: {G.number_of_nodes()}")
print(f"Number of edges: {G.number_of_edges()}")

# Access node attributes
node_data = G.nodes['DOID:0001816']
print(f"Name: {node_data['name']}")
print(f"Source: {node_data['source']}")

# Find relationships
for source, target, edge_data in G.edges(data=True):
    print(f"{source} --[{edge_data['type']}]--> {target}")
```

### 🔮 Future Developments

- Integration with other biomedical sources (UniProt, DrugBank, etc.)
- Implementation of link prediction algorithms
- Community detection and clustering analysis
- Export to Neo4j or other graph databases
- Integration with text mining pipelines for dynamic enrichment
- Interactive graph visualization

### 📄 License

Academic project - FDSML 2024/25
